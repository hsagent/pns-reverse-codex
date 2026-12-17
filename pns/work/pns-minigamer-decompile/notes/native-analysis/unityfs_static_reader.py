"""Bounded data-only UnityFS reader for the authorized installed APK copy.

Layout cross-checked with UnityPy BundleFile.py and AssetStudio BundleFile.cs.
No Unity runtime, target native library, Lua VM, package installation or
external dependency is loaded. Returned node names are never extraction paths.
"""
import lzma
import struct

MAX_BLOCK=128*1024**2


def lz4_block(data,expected):
    if not 0<=expected<=MAX_BLOCK:
        raise ValueError('LZ4 output limit')
    data=memoryview(data)
    out=bytearray()
    pos=0
    def extension(length):
        nonlocal pos
        if length==15:
            while True:
                if pos>=len(data):
                    raise ValueError('Truncated LZ4 length')
                value=data[pos];pos+=1;length+=value
                if value!=255:
                    break
        return length
    while pos<len(data):
        token=data[pos];pos+=1
        literals=extension(token>>4)
        if pos+literals>len(data) or len(out)+literals>expected:
            raise ValueError('Invalid LZ4 literals')
        out.extend(data[pos:pos+literals]);pos+=literals
        if pos==len(data):
            break
        if pos+2>len(data):
            raise ValueError('Truncated LZ4 offset')
        offset=data[pos]|(data[pos+1]<<8);pos+=2
        if not 0<offset<=len(out):
            raise ValueError('Invalid LZ4 offset')
        length=extension(token&15)+4
        if len(out)+length>expected:
            raise ValueError('LZ4 output exceeds declared size')
        pattern=bytes(out[-offset:])
        out.extend((pattern*((length+offset-1)//offset))[:length])
    if len(out)!=expected:
        raise ValueError('LZ4 output size mismatch')
    return bytes(out)


def decompress(data,expected,flags):
    kind=flags&63
    if kind==0:
        result=bytes(data)
    elif kind in (2,3):
        return lz4_block(data,expected)
    elif kind==1:
        if len(data)<5 or not 0<=expected<=MAX_BLOCK:
            raise ValueError('Invalid LZMA block')
        decoder=lzma.LZMADecompressor(format=lzma.FORMAT_ALONE,memlimit=256*1024**2)
        result=decoder.decompress(bytes(data[:5])+expected.to_bytes(8,'little')+bytes(data[5:]),
                                  max_length=expected+1)
    else:
        raise ValueError('Unsupported UnityFS compression')
    if len(result)!=expected or expected>MAX_BLOCK:
        raise ValueError('UnityFS block size mismatch')
    return result


class Reader:
    def __init__(self,data):
        self.data=memoryview(data)
        self.pos=0

    def take(self,size):
        if size<0 or self.pos+size>len(self.data):
            raise ValueError('Truncated UnityFS structure')
        result=self.data[self.pos:self.pos+size];self.pos+=size
        return result

    def number(self,fmt):
        return struct.unpack('>'+fmt,self.take(struct.calcsize('>'+fmt)))[0]

    def string(self):
        start=self.pos
        while self.pos<len(self.data) and self.pos-start<=512:
            if self.data[self.pos]==0:
                result=bytes(self.data[start:self.pos]).decode('utf-8')
                self.pos+=1
                return result
            self.pos+=1
        raise ValueError('Invalid UnityFS string')

    def align(self):
        self.take((-self.pos)%16)


def bundle_header(data):
    r=Reader(data)
    if r.string()!='UnityFS':
        raise ValueError('Expected UnityFS signature')
    version=r.number('I')
    if version not in (6,7,8):
        raise ValueError('Unsupported UnityFS version')
    player,engine=r.string(),r.string()
    size,compressed,uncompressed,flags=r.number('Q'),r.number('I'),r.number('I'),r.number('I')
    if not r.pos<=size<=len(data) or compressed>16*1024**2 or uncompressed>16*1024**2:
        raise ValueError('Invalid UnityFS header bounds')
    if version>=7:
        r.align()
    return {'version':version,'player':player,'engine':engine,'size':size,
            'compressed_info':compressed,'uncompressed_info':uncompressed,
            'flags':flags,'header_end':r.pos}


def read_bundle(data,*,payload=True,prefix_bytes=None):
    header=bundle_header(data)
    data=memoryview(data)[:header['size']]
    r=Reader(data);r.pos=header['header_end']
    if header['flags']&128:
        info_start=header['size']-header['compressed_info']
        packed=data[info_start:]
    else:
        packed=r.take(header['compressed_info'])
        info_start=r.pos
    info=Reader(decompress(packed,header['uncompressed_info'],header['flags']))
    info.take(16)
    count=info.number('I')
    if count>100000:
        raise ValueError('UnityFS block count limit')
    blocks=[(info.number('I'),info.number('I'),info.number('H')) for _ in range(count)]
    node_count=info.number('I')
    if node_count>100000:
        raise ValueError('UnityFS node count limit')
    nodes=[{'offset':info.number('Q'),'size':info.number('Q'),
            'flags':info.number('I'),'name':info.string()} for _ in range(node_count)]
    total=sum(row[0] for row in blocks)
    if any(node['offset']+node['size']>total for node in nodes):
        raise ValueError('UnityFS node outside declared data')
    if not payload:
        return header,nodes,None
    wanted=total if prefix_bytes is None else prefix_bytes
    if type(wanted) is not int or not 0<=wanted<=min(total,MAX_BLOCK):
        raise ValueError('UnityFS bundle output limit')
    if header['flags']&512:
        r.align()
    data_end=header['size']-header['compressed_info'] if header['flags']&128 else header['size']
    if r.pos+sum(block[1] for block in blocks)>data_end:
        raise ValueError('UnityFS compressed data exceeds its bundle')
    out=bytearray()
    for uncompressed,compressed,flags in blocks:
        if len(out)>=wanted:
            break
        out.extend(decompress(r.take(compressed),uncompressed,flags))
    return header,nodes,bytes(out[:wanted])
