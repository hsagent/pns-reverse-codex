// 0x180001180 CardMasterMergeLogic_get_card_place_steps

void *__fastcall CardMasterMergeLogic_get_card_place_steps(void *frame, void *args)
{
  _QWORD *v4; // r14
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  int v12; // r12d
  __int64 v13; // rax
  _DWORD *v14; // rsi
  __int64 v15; // rax
  _DWORD *v16; // rdi
  _DWORD *v17; // rcx
  __int64 (__fastcall *v18)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  char v19; // al
  __int64 v20; // rsi
  __int64 v21; // rbx
  __int64 (__fastcall *v22)(__int64, __int64); // rax
  __int64 v23; // rax
  __int64 v24; // rax
  _DWORD *v25; // rdi
  _DWORD *v26; // rcx
  int v27; // esi
  __int64 v28; // rsi
  int v29; // eax
  int v30; // edi
  __int64 v31; // rax
  _DWORD *v32; // rcx
  __int64 (__fastcall *v33)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v34; // rbx
  __int64 v35; // rsi
  __int64 v36; // r14
  _DWORD *v37; // rcx
  _DWORD *v38; // rcx
  __int64 (__fastcall *v39)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v40)(_BYTE *, __int64, __int64); // r15
  _DWORD *v41; // rbx
  __int64 v42; // rdi
  __int64 v43; // rsi
  bool v44; // cf
  __int64 (__fastcall *v45)(__int64, __int64); // rax
  _DWORD *v46; // r8
  _DWORD *v47; // r9
  __int64 v48; // rax
  __int64 v49; // rax
  _DWORD *v50; // r9
  __int64 v51; // rax
  __int64 (__fastcall *v52)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, __int64); // r13
  _DWORD *v53; // rbx
  _DWORD *v54; // rdi
  _DWORD *v55; // rbp
  __int64 v56; // rax
  __int64 v57; // rax
  __int64 v58; // rax
  _DWORD *v59; // rcx
  _DWORD *v60; // rcx
  _DWORD *v61; // rcx
  _DWORD *v62; // rcx
  _DWORD *v63; // rcx
  _DWORD *v64; // rcx
  _DWORD *v65; // rcx
  _BYTE v67[8]; // [rsp+30h] [rbp-A8h] BYREF
  __int64 v68; // [rsp+38h] [rbp-A0h]
  _QWORD *v69; // [rsp+48h] [rbp-90h]
  _DWORD *v70; // [rsp+50h] [rbp-88h] BYREF
  _DWORD *v71; // [rsp+58h] [rbp-80h]
  _DWORD *v72; // [rsp+60h] [rbp-78h]
  _DWORD *v73; // [rsp+68h] [rbp-70h]
  _DWORD *v74; // [rsp+70h] [rbp-68h]
  _DWORD *v75; // [rsp+78h] [rbp-60h]
  _DWORD *v76; // [rsp+80h] [rbp-58h]
  _DWORD *v77; // [rsp+88h] [rbp-50h]
  _DWORD *v78; // [rsp+90h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v67, 0, 104);
  v68 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v69 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v67, args, 6, &v70) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v70;
  if ( v70 )
    ++*v70;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
LABEL_33:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
    goto LABEL_33;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v10 = (*v7)-- == 1;
  if ( !v10 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v71 )
    ++*v71;
  if ( v72 )
    ++*v72;
  if ( v74 )
    ++*v74;
  if ( v75 )
    ++*v75;
  v12 = 1;
  v13 = v11(1, 4);
  v14 = 0;
  v15 = v6(0, v9, 1, 0, v13, 0);
  if ( !v15 )
    goto LABEL_124;
  v16 = (_DWORD *)v15;
  v17 = v76;
  v76 = (_DWORD *)v15;
  if ( !v17 )
  {
    v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    goto LABEL_35;
  }
  v10 = (*v17)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
  v16 = v76;
  v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  if ( v76 )
  {
LABEL_35:
    ++*v16;
    v19 = 0;
    v20 = v4[4];
    if ( !v20 )
      goto LABEL_36;
    goto LABEL_29;
  }
  v19 = 1;
  v16 = 0;
  v20 = v4[4];
  if ( !v20 )
  {
LABEL_36:
    v21 = 0;
    if ( !v19 )
    {
      v10 = (*v16)-- == 1;
      if ( v10 )
        goto LABEL_38;
    }
    goto LABEL_39;
  }
LABEL_29:
  ++*(_DWORD *)v20;
  if ( !v16 )
    goto LABEL_36;
  v21 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v16, v20);
  v10 = (*v16)-- == 1;
  if ( v10 )
LABEL_38:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v16 + 1) + 48LL))(v16);
LABEL_39:
  if ( v20 )
  {
    v10 = (*(_DWORD *)v20)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
  }
  v22 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v73 )
    ++*v73;
  v12 = 1;
  v23 = v22(1, 1);
  v14 = 0;
  v24 = v18(0, v21, 1, 0, v23, 0);
  if ( !v24 )
    goto LABEL_124;
  v25 = (_DWORD *)v24;
  v26 = v77;
  v77 = (_DWORD *)v24;
  if ( v26 )
  {
    v10 = (*v26)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v26 + 1) + 48LL))();
    v25 = v77;
    if ( !v77 )
      goto LABEL_73;
  }
  ++*v25;
  v27 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v25);
  v10 = (*v25)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v25 + 1) + 48LL))(v25);
  if ( v27 < 0 )
    goto LABEL_73;
  if ( v27 )
  {
    v28 = *(_QWORD *)(qword_180011940 + 240);
    if ( !v28 )
      goto LABEL_73;
  }
  else
  {
    v28 = *(_QWORD *)(qword_180011940 + 232);
    if ( !v28 )
      goto LABEL_73;
  }
  ++*(_DWORD *)v28;
  v29 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
  if ( v29 < 0 )
    goto LABEL_73;
  if ( !v29 )
  {
    v10 = (*(_DWORD *)v28)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
    v39 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v40 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 64);
    v41 = v77;
    if ( v77 )
      ++*v77;
    v42 = v4[4];
    if ( v42 )
    {
      ++*(_DWORD *)v42;
      if ( !v41 )
      {
        v43 = 0;
LABEL_92:
        v10 = (*(_DWORD *)v42)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
LABEL_94:
        v45 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        v46 = (_DWORD *)v4[5];
        if ( v46 )
          ++*v46;
        v47 = (_DWORD *)v4[6];
        if ( v47 )
          ++*v47;
        v48 = v45(1, 2);
        v49 = v39(0, v43, 1, 0, v48, 0);
        v50 = (_DWORD *)v4[6];
        if ( v50 )
          ++*v50;
        v51 = v40(v67, 1, v49);
        if ( !v51 || (v28 = v51, (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v51) < 0) )
        {
          v14 = 0;
          v12 = 1;
          v37 = v70;
          if ( v70 )
            goto LABEL_74;
          goto LABEL_125;
        }
        goto LABEL_58;
      }
      v43 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v41, v42);
      v10 = (*v41)-- == 1;
      if ( v10 )
      {
LABEL_84:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v41 + 1) + 48LL))(v41);
        if ( !v42 )
          goto LABEL_94;
        goto LABEL_92;
      }
    }
    else
    {
      v43 = 0;
      if ( !v41 )
        goto LABEL_94;
      v10 = (*v41)-- == 1;
      if ( v10 )
        goto LABEL_84;
    }
    if ( !v42 )
      goto LABEL_94;
    goto LABEL_92;
  }
LABEL_58:
  v30 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
  v10 = (*(_DWORD *)v28)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
  if ( v30 != -1 )
  {
    if ( v30 )
    {
      v14 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
      v44 = v14 == 0;
LABEL_123:
      v12 = 2 - v44;
      goto LABEL_124;
    }
    v14 = 0;
    v31 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( !v31 )
      goto LABEL_124;
    v32 = v78;
    v78 = (_DWORD *)v31;
    if ( v32 )
    {
      v10 = (*v32)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
    }
    v33 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v34 = v70;
    if ( v70 )
      ++*v70;
    v35 = v4[7];
    if ( v35 )
    {
      ++*(_DWORD *)v35;
      if ( !v34 )
      {
        v36 = 0;
LABEL_109:
        v10 = (*(_DWORD *)v35)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v35 + 8) + 48LL))(v35);
LABEL_111:
        v52 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, __int64))(qword_180011940 + 40);
        v53 = v76;
        if ( v76 )
          ++*v76;
        v54 = v77;
        if ( v77 )
          ++*v77;
        v55 = v78;
        if ( v78 )
          ++*v78;
        v14 = 0;
        v56 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
        v12 = 1;
        v57 = v52(1, 4, v53, v54, v55, v56);
        v58 = v33(0, v36, 1, 0, v57, 0);
        if ( v58 )
        {
          v10 = (*(_DWORD *)v58)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
          v14 = v78;
          if ( v78 )
            ++*v78;
          v44 = v14 == 0;
          goto LABEL_123;
        }
LABEL_124:
        v37 = v70;
        if ( v70 )
          goto LABEL_74;
LABEL_125:
        v38 = v71;
        if ( !v71 )
          goto LABEL_128;
        goto LABEL_126;
      }
      v36 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v34, v35);
      v10 = (*v34)-- == 1;
      if ( v10 )
      {
LABEL_71:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v34 + 1) + 48LL))(v34);
        if ( !v35 )
          goto LABEL_111;
        goto LABEL_109;
      }
    }
    else
    {
      v36 = 0;
      if ( !v34 )
        goto LABEL_111;
      v10 = (*v34)-- == 1;
      if ( v10 )
        goto LABEL_71;
    }
    if ( !v35 )
      goto LABEL_111;
    goto LABEL_109;
  }
LABEL_73:
  v14 = 0;
  v37 = v70;
  if ( !v70 )
    goto LABEL_125;
LABEL_74:
  v10 = (*v37)-- == 1;
  if ( !v10 )
    goto LABEL_125;
  (*(void (**)(void))(*((_QWORD *)v37 + 1) + 48LL))();
  v38 = v71;
  if ( !v71 )
    goto LABEL_128;
LABEL_126:
  v10 = (*v38)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v38 + 1) + 48LL))();
LABEL_128:
  v59 = v72;
  if ( v72 )
  {
    v10 = (*v72)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
  }
  v60 = v73;
  if ( v73 )
  {
    v10 = (*v73)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
  }
  v61 = v74;
  if ( v74 )
  {
    v10 = (*v74)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
  }
  v62 = v75;
  if ( v75 )
  {
    v10 = (*v75)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v62 + 1) + 48LL))();
  }
  v63 = v76;
  if ( v76 )
  {
    v10 = (*v76)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v63 + 1) + 48LL))();
  }
  v64 = v77;
  if ( v77 && (v10 = *v77 == 1, --*v77, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v64 + 1) + 48LL))();
    v65 = v78;
    if ( !v78 )
      goto LABEL_147;
  }
  else
  {
    v65 = v78;
    if ( !v78 )
      goto LABEL_147;
  }
  v10 = (*v65)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v65 + 1) + 48LL))();
    if ( v12 == 1 )
      goto LABEL_148;
    goto LABEL_154;
  }
LABEL_147:
  if ( v12 == 1 )
  {
LABEL_148:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_154:
  if ( v14 )
    return v14;
  v14 = *(_DWORD **)(qword_180011940 + 224);
  if ( v14 )
  {
    ++*v14;
    return v14;
  }
  return 0;
}


// 0x180001940 CardMasterMergeLogic_build_cell_datas

void *__fastcall CardMasterMergeLogic_build_cell_datas(void *frame, void *args)
{
  _QWORD *v4; // r12
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  __int64 *v6; // r12
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v8; // rbx
  __int64 v9; // rsi
  __int64 v10; // rdi
  bool v11; // zf
  __int64 (__fastcall *v12)(__int64, __int64); // rax
  int v13; // r15d
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  _DWORD *v17; // rcx
  __int64 (__fastcall *v18)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v19; // rbx
  __int64 v20; // rsi
  __int64 v21; // rdi
  __int64 (__fastcall *v22)(__int64, __int64); // rax
  __int64 v23; // rax
  __int64 v24; // rax
  _DWORD *v25; // rcx
  _QWORD *v26; // r14
  __int64 v27; // rax
  __int64 v28; // rsi
  _DWORD *v29; // rdi
  __int64 v30; // rax
  _DWORD *v31; // rcx
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v33; // rbp
  __int64 v34; // rbx
  __int64 (__fastcall *v35)(__int64, __int64); // rax
  __int64 v36; // rax
  __int64 v37; // rax
  __int64 v38; // rbx
  int v39; // ebp
  _DWORD *v40; // rcx
  _DWORD *v41; // rcx
  _DWORD *v42; // rcx
  __int64 v43; // rax
  _DWORD *v44; // rcx
  __int64 (__fastcall *v45)(_QWORD, _DWORD *, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v46; // rsi
  __int64 v47; // rax
  __int64 v48; // rax
  __int64 (__fastcall *v49)(__int64, __int64, _DWORD *, __int64); // r13
  _DWORD *v50; // rsi
  __int64 (__fastcall *v51)(__int64, _DWORD *, __int64); // r15
  _DWORD *v52; // rdi
  __int64 v53; // rbp
  __int64 v54; // rbx
  _DWORD *v55; // rcx
  _DWORD *v56; // rcx
  _DWORD *v57; // rcx
  _DWORD *v58; // rcx
  _DWORD *v59; // rcx
  _DWORD *v60; // rcx
  _DWORD *v61; // rcx
  _DWORD *v62; // rcx
  _DWORD *v63; // rcx
  _DWORD *v64; // rcx
  _DWORD *v65; // rcx
  _DWORD *v66; // rcx
  _DWORD *v67; // rcx
  _DWORD *v68; // rcx
  _DWORD *v70; // rdx
  __int64 v71; // rax
  __int64 v72; // rax
  __int64 v73; // rax
  __int64 v74; // rdi
  __int64 v75; // rax
  _BOOL8 v76; // rbx
  __int64 v77; // rax
  _DWORD *v78; // rcx
  __int64 (__fastcall *v79)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v80; // rbx
  __int64 v81; // rdi
  __int64 v82; // rsi
  __int64 (__fastcall *v83)(__int64, __int64); // rax
  __int64 v84; // rax
  __int64 v85; // rax
  _DWORD *v86; // rsi
  _DWORD *v87; // rcx
  int v88; // edi
  __int64 (__fastcall *v89)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v90; // rdi
  __int64 v91; // r15
  _DWORD *v92; // rax
  _DWORD *v93; // rcx
  __int64 (__fastcall *v94)(__int64, __int64, __int64); // rsi
  __int64 (__fastcall *v95)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v96; // rbp
  __int64 v97; // rbx
  __int64 v98; // rdi
  __int64 (__fastcall *v99)(__int64, __int64); // rbp
  _DWORD *v100; // r8
  _DWORD *v101; // r9
  __int64 v102; // rax
  __int64 v103; // rax
  __int64 v104; // rax
  __int64 v105; // rax
  _DWORD *v106; // rsi
  int v107; // edi
  _QWORD *v108; // r14
  __int64 v109; // rax
  __int64 v110; // rdi
  __int64 v111; // rsi
  __int64 (__fastcall *v112)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v113; // rbp
  __int64 v114; // rbx
  int v115; // eax
  __int64 v116; // r13
  _DWORD *v117; // rcx
  __int64 (__fastcall *v118)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v119; // rbx
  __int64 v120; // rdi
  __int64 v121; // rsi
  __int64 (__fastcall *v122)(__int64, __int64); // rax
  __int64 v123; // rax
  __int64 v124; // rax
  _DWORD *v125; // rcx
  _DWORD *v126; // rbp
  _DWORD *v127; // rbx
  __int64 v128; // rax
  __int64 (__fastcall *v129)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, __int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *); // r14
  _DWORD *v130; // rcx
  __int64 (__fastcall *v131)(char *, __int64); // rax
  __int64 v132; // rax
  __int64 v133; // rsi
  int v134; // edi
  _DWORD *v135; // rdi
  _DWORD *v136; // rax
  _DWORD *v137; // rcx
  _DWORD *v138; // rax
  __int64 v139; // rsi
  __int64 v140; // r15
  __int64 (__fastcall *v141)(__int64, __int64, _DWORD *); // rbp
  __int64 (__fastcall *v142)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v143; // rdi
  __int64 v144; // rbx
  __int64 v145; // rsi
  __int64 (__fastcall *v146)(__int64, __int64); // rax
  _DWORD *v147; // r9
  __int64 v148; // rax
  __int64 v149; // rax
  _DWORD *v150; // rsi
  __int64 v151; // rdi
  int v152; // eax
  __int64 v153; // rax
  __int64 v154; // rdi
  _DWORD *v155; // rbp
  __int64 (__fastcall *v156)(char *, __int64); // rax
  __int64 v157; // rax
  __int64 v158; // rsi
  int v159; // ebx
  _DWORD *v160; // rax
  _DWORD *v161; // rbx
  __int64 (__fastcall *v162)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v163; // rsi
  __int64 v164; // rax
  __int64 v165; // r15
  __int64 (__fastcall *v166)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v167; // rbp
  __int64 v168; // rbx
  __int64 v169; // rsi
  __int64 (__fastcall *v170)(__int64, __int64); // rax
  _DWORD *v171; // r9
  __int64 v172; // rax
  __int64 v173; // rax
  _DWORD *v174; // rsi
  _DWORD *v175; // rbp
  __int64 v176; // rbx
  int v177; // eax
  __int64 v178; // rax
  __int64 v179; // r14
  _DWORD *v180; // rdi
  _DWORD *v181; // rsi
  int v182; // ebx
  _DWORD *v183; // r8
  _DWORD *v184; // rax
  _DWORD *v185; // rcx
  _DWORD *v186; // rdx
  _DWORD *v187; // rbx
  _DWORD *v188; // rsi
  __int64 v189; // rax
  __int64 v190; // rsi
  _DWORD *v191; // rdi
  int v192; // ebx
  __int64 (__fastcall *v193)(__int64, _QWORD); // rdi
  _DWORD *v194; // rbx
  __int64 (__fastcall *v195)(__int64, _QWORD); // rbp
  __int64 v196; // rax
  __int64 v197; // rax
  __int64 v198; // rax
  __int64 v199; // rdi
  __int64 v200; // rax
  _DWORD *v201; // rcx
  __int64 (__fastcall *v202)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v203; // rbx
  __int64 v204; // rdi
  __int64 (__fastcall *v205)(__int64, __int64); // rax
  __int64 v206; // rax
  __int64 v207; // rax
  __int64 v208; // rbx
  int v209; // edi
  _DWORD *v210; // rcx
  _DWORD *v211; // rcx
  _DWORD *v212; // rcx
  _DWORD *v213; // [rsp+98h] [rbp-160h]
  __int64 v214; // [rsp+A0h] [rbp-158h] BYREF
  _DWORD *v215; // [rsp+A8h] [rbp-150h]
  _DWORD *v216; // [rsp+B0h] [rbp-148h]
  _DWORD *v217; // [rsp+B8h] [rbp-140h]
  char v218[8]; // [rsp+C0h] [rbp-138h] BYREF
  __int64 v219; // [rsp+C8h] [rbp-130h]
  _QWORD *v220; // [rsp+D8h] [rbp-120h]
  _DWORD *v221; // [rsp+E0h] [rbp-118h] BYREF
  _DWORD *v222; // [rsp+E8h] [rbp-110h]
  _DWORD *v223; // [rsp+F0h] [rbp-108h]
  _DWORD *v224; // [rsp+F8h] [rbp-100h]
  _DWORD *v225; // [rsp+100h] [rbp-F8h]
  _DWORD *v226; // [rsp+108h] [rbp-F0h]
  _DWORD *v227; // [rsp+110h] [rbp-E8h]
  _DWORD *v228; // [rsp+118h] [rbp-E0h]
  _DWORD *v229; // [rsp+120h] [rbp-D8h]
  _DWORD *v230; // [rsp+128h] [rbp-D0h]
  _DWORD *v231; // [rsp+130h] [rbp-C8h]
  _DWORD *v232; // [rsp+138h] [rbp-C0h]
  _DWORD *v233; // [rsp+140h] [rbp-B8h]
  _DWORD *v234; // [rsp+148h] [rbp-B0h]
  __int64 (__fastcall *v235)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+158h] [rbp-A0h]
  _DWORD *v236; // [rsp+160h] [rbp-98h]
  __int64 (__fastcall *v237)(__int64, __int64, _DWORD *); // [rsp+168h] [rbp-90h]
  _DWORD *v238; // [rsp+170h] [rbp-88h]
  _DWORD *v239; // [rsp+178h] [rbp-80h]
  _DWORD *v240; // [rsp+180h] [rbp-78h]
  _DWORD *v241; // [rsp+188h] [rbp-70h]
  _DWORD *v242; // [rsp+190h] [rbp-68h]
  _DWORD *v243; // [rsp+198h] [rbp-60h]
  __int64 (__fastcall *v244)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, __int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *); // [rsp+1A0h] [rbp-58h]
  _DWORD *v245; // [rsp+1A8h] [rbp-50h]
  _DWORD *v246; // [rsp+1B0h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v218, 0, 144);
  v219 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v220 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v218, args, 5, &v221) )
    return 0;
  v6 = v4 + 3;
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v8 = v221;
  if ( v221 )
    ++*v221;
  v9 = *v6;
  if ( !*v6 )
  {
    v10 = 0;
    if ( !v8 )
      goto LABEL_15;
    v11 = (*v8)-- == 1;
    if ( v11 )
      goto LABEL_9;
LABEL_13:
    if ( !v9 )
      goto LABEL_15;
LABEL_14:
    v11 = (*(_DWORD *)v9)-- == 1;
    if ( !v11 )
      goto LABEL_15;
LABEL_29:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
    goto LABEL_15;
  }
  ++*(_DWORD *)v9;
  if ( !v8 )
  {
    v10 = 0;
    v11 = (*(_DWORD *)v9)-- == 1;
    if ( !v11 )
      goto LABEL_15;
    goto LABEL_29;
  }
  v10 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v8, v9);
  v11 = (*v8)-- == 1;
  if ( !v11 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
  if ( v9 )
    goto LABEL_14;
LABEL_15:
  v12 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v224 )
    ++*v224;
  v13 = 1;
  v14 = v12(1, 1);
  v15 = 0;
  v16 = v7(0, v10, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_100;
  v17 = v226;
  v226 = (_DWORD *)v16;
  if ( v17 )
  {
    v11 = (*v17)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
  }
  v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v19 = v221;
  if ( v221 )
    ++*v221;
  v20 = *v6;
  if ( *v6 )
  {
    ++*(_DWORD *)v20;
    if ( !v19 )
    {
      v21 = 0;
      v11 = (*(_DWORD *)v20)-- == 1;
      if ( !v11 )
        goto LABEL_34;
      goto LABEL_82;
    }
    v21 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v19, v20);
    v11 = (*v19)-- == 1;
    if ( v11 )
      goto LABEL_26;
  }
  else
  {
    v21 = 0;
    if ( !v19 )
      goto LABEL_34;
    v11 = (*v19)-- == 1;
    if ( v11 )
    {
LABEL_26:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v19 + 1) + 48LL))(v19);
      if ( !v20 )
        goto LABEL_34;
LABEL_33:
      v11 = (*(_DWORD *)v20)-- == 1;
      if ( !v11 )
        goto LABEL_34;
LABEL_82:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
      goto LABEL_34;
    }
  }
  if ( v20 )
    goto LABEL_33;
LABEL_34:
  v22 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v225 )
    ++*v225;
  v13 = 1;
  v23 = v22(1, 1);
  v15 = 0;
  v24 = v18(0, v21, 1, 0, v23, 0);
  if ( !v24 )
    goto LABEL_100;
  v25 = v227;
  v227 = (_DWORD *)v24;
  if ( v25 )
  {
    v11 = (*v25)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v25 + 1) + 48LL))();
  }
  v26 = v220;
  (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180011940 + 8))(&v214, 0, 24);
  v214 = 0;
  v27 = (*(__int64 (__fastcall **)(_QWORD))(qword_180011940 + 440))(0);
  if ( !v27 )
  {
LABEL_99:
    v15 = 0;
    goto LABEL_100;
  }
  v28 = v27;
  v29 = v223;
  if ( !v223 )
    goto LABEL_61;
  ++*v223;
  v215 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v29);
  v11 = (*v29)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v29 + 1) + 48LL))(v29);
  if ( !v215 )
    goto LABEL_61;
  v30 = (*(__int64 (**)(void))(qword_180011940 + 112))();
  if ( v30 )
  {
    while ( 1 )
    {
      v31 = v216;
      v216 = (_DWORD *)v30;
      if ( v31 )
      {
        v11 = (*v31)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v31 + 1) + 48LL))();
      }
      v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v33 = v26[4];
      if ( v33 )
      {
        ++*(_DWORD *)v33;
        v34 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v33, 1);
        v11 = (*(_DWORD *)v33)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v33 + 8) + 48LL))(v33);
      }
      else
      {
        v34 = 0;
      }
      v35 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
      if ( v216 )
        ++*v216;
      v36 = v35(1, 1);
      v37 = v32(0, v34, 1, 0, v36, 0);
      if ( !v37 )
        goto LABEL_99;
      v38 = v37;
      v39 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 432))(v28, v37);
      v11 = (*(_DWORD *)v38)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v38 + 8) + 48LL))(v38);
      if ( v39 == -1 )
        break;
      v30 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v215);
      if ( !v30 )
        goto LABEL_60;
    }
    v11 = (*(_DWORD *)v28)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
    goto LABEL_99;
  }
LABEL_60:
  if ( (*(__int64 (**)(void))(qword_180011940 + 296))() )
  {
LABEL_61:
    v11 = (*(_DWORD *)v28)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
    v28 = 0;
  }
  v40 = v215;
  if ( v215 )
  {
    v11 = (*v215)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v40 + 1) + 48LL))();
  }
  v41 = v216;
  if ( v216 )
  {
    v11 = (*v216)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v41 + 1) + 48LL))();
  }
  if ( !v28 )
    goto LABEL_444;
  v42 = v228;
  v228 = (_DWORD *)v28;
  if ( v42 )
  {
    v11 = (*v42)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v42 + 1) + 48LL))();
  }
  v15 = 0;
  v43 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(3, 0);
  if ( !v43 )
  {
LABEL_100:
    v55 = v221;
    if ( !v221 )
      goto LABEL_103;
    goto LABEL_101;
  }
  v44 = v229;
  v229 = (_DWORD *)v43;
  if ( v44 )
  {
    v11 = (*v44)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v44 + 1) + 48LL))();
  }
  v45 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v46 = v6[2];
  if ( v46 )
  {
    ++*(_DWORD *)v46;
    v47 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v46, 1);
    v11 = (*(_DWORD *)v46)-- == 1;
    v217 = (_DWORD *)v47;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
  }
  else
  {
    v217 = 0;
  }
  v48 = qword_180011940;
  v49 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_180011940 + 40);
  v50 = (_DWORD *)v6[3];
  if ( v50 )
  {
    ++*v50;
    v48 = qword_180011940;
  }
  v51 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64))(v48 + 32);
  v52 = v221;
  if ( v221 )
    ++*v221;
  v53 = v6[4];
  if ( !v53 )
  {
    v54 = 0;
    if ( !v52 )
      goto LABEL_153;
    v11 = (*v52)-- == 1;
    if ( v11 )
    {
LABEL_91:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v52 + 1) + 48LL))(v52);
      if ( !v53 )
        goto LABEL_153;
      goto LABEL_151;
    }
LABEL_95:
    if ( !v53 )
      goto LABEL_153;
    goto LABEL_151;
  }
  ++*(_DWORD *)v53;
  if ( v52 )
  {
    v54 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v52, v53);
    v11 = (*v52)-- == 1;
    if ( v11 )
      goto LABEL_91;
    goto LABEL_95;
  }
  v54 = 0;
LABEL_151:
  v11 = (*(_DWORD *)v53)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v53 + 8) + 48LL))(v53);
LABEL_153:
  v70 = (_DWORD *)v6[3];
  if ( v70 )
    ++*v70;
  v71 = v51(v54, v70, 7);
  v13 = 1;
  v72 = v49(1, 2, v50, v71);
  v15 = 0;
  v73 = v45(0, v217, 1, 0, v72, 0);
  if ( !v73 )
    goto LABEL_100;
  v74 = v73;
  v75 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v73);
  if ( !v75 )
  {
LABEL_444:
    v15 = 0;
    v55 = v221;
    if ( !v221 )
      goto LABEL_103;
    goto LABEL_101;
  }
  v217 = (_DWORD *)v75;
  v11 = (*(_DWORD *)v74)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v74 + 8) + 48LL))(v74);
  while ( 1 )
  {
    v77 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v217);
    if ( !v77 )
    {
      v76 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
      v212 = v217;
      v11 = (*v217)-- == 1;
      if ( !v11 )
        goto LABEL_443;
      goto LABEL_437;
    }
    v78 = v230;
    v230 = (_DWORD *)v77;
    if ( v78 )
    {
      v11 = (*v78)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v78 + 1) + 48LL))();
    }
    v79 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v80 = v222;
    if ( v222 )
      ++*v222;
    v81 = v6[5];
    if ( !v81 )
    {
      v82 = 0;
      if ( !v80 )
        goto LABEL_178;
      v11 = (*v80)-- == 1;
      if ( !v11 )
      {
LABEL_173:
        if ( !v81 )
          goto LABEL_178;
        goto LABEL_176;
      }
      goto LABEL_169;
    }
    ++*(_DWORD *)v81;
    if ( v80 )
    {
      v82 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v80, v81);
      v11 = (*v80)-- == 1;
      if ( !v11 )
        goto LABEL_173;
LABEL_169:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v80 + 1) + 48LL))(v80);
      if ( !v81 )
        goto LABEL_178;
      goto LABEL_176;
    }
    v82 = 0;
LABEL_176:
    v11 = (*(_DWORD *)v81)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v81 + 8) + 48LL))(v81);
LABEL_178:
    v83 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v230 )
      ++*v230;
    v84 = v83(1, 1);
    v85 = v79(0, v82, 1, 0, v84, 0);
    if ( !v85 )
      break;
    v86 = (_DWORD *)v85;
    v87 = v231;
    v231 = (_DWORD *)v85;
    if ( v87 )
    {
      v11 = (*v87)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v87 + 1) + 48LL))();
      v86 = v231;
      if ( !v231 )
        break;
    }
    ++*v86;
    v88 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v86);
    v11 = (*v86)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v86 + 1) + 48LL))(v86);
    if ( !v88 )
    {
      v92 = (_DWORD *)v6[7];
      if ( v92 )
      {
        ++*v92;
        v93 = v232;
        v232 = v92;
        if ( !v93 )
          goto LABEL_218;
LABEL_216:
        v11 = (*v93)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v93 + 1) + 48LL))();
        goto LABEL_218;
      }
      LODWORD(v76) = 1;
LABEL_442:
      v212 = v217;
      v11 = (*v217)-- == 1;
      if ( !v11 )
        goto LABEL_443;
LABEL_437:
      (*(void (**)(void))(*((_QWORD *)v212 + 1) + 48LL))();
      v13 = 1;
      if ( v76 )
        goto LABEL_444;
      goto LABEL_446;
    }
    if ( v88 == -1 )
      break;
    v89 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v90 = v6[1];
    if ( v90 )
    {
      ++*(_DWORD *)v90;
      v91 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v90, 1);
      v11 = (*(_DWORD *)v90)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v90 + 8) + 48LL))(v90);
    }
    else
    {
      v91 = 0;
    }
    v94 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
    v95 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v96 = v231;
    if ( v231 )
      ++*v231;
    v97 = v6[5];
    if ( !v97 )
    {
      v98 = 0;
      if ( !v96 )
        goto LABEL_210;
      v11 = (*v96)-- == 1;
      if ( !v11 )
      {
LABEL_205:
        if ( !v97 )
          goto LABEL_210;
        goto LABEL_208;
      }
      goto LABEL_201;
    }
    ++*(_DWORD *)v97;
    if ( v96 )
    {
      v98 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v96, v97);
      v11 = (*v96)-- == 1;
      if ( !v11 )
        goto LABEL_205;
LABEL_201:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v96 + 1) + 48LL))(v96);
      if ( !v97 )
        goto LABEL_210;
      goto LABEL_208;
    }
    v98 = 0;
LABEL_208:
    v11 = (*(_DWORD *)v97)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
LABEL_210:
    v99 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    v100 = (_DWORD *)v6[6];
    if ( v100 )
      ++*v100;
    v101 = (_DWORD *)v6[7];
    if ( v101 )
      ++*v101;
    LODWORD(v76) = 1;
    v102 = v99(1, 2);
    v103 = v95(0, v98, 1, 0, v102, 0);
    v104 = v94(1, 1, v103);
    v105 = v89(0, v91, 1, 0, v104, 0);
    if ( !v105 )
      goto LABEL_442;
    v93 = v232;
    v232 = (_DWORD *)v105;
    if ( v93 )
      goto LABEL_216;
LABEL_218:
    v106 = v231;
    if ( !v231 )
      break;
    ++*v231;
    v107 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v106);
    v11 = (*v106)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v106 + 1) + 48LL))(v106);
    if ( !v107 )
    {
      v110 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
      goto LABEL_232;
    }
    if ( v107 == -1 )
      break;
    v108 = v220;
    (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180011940 + 8))(&v214, 0, 24);
    v214 = 0;
    v109 = (*(__int64 (__fastcall **)(_QWORD))(qword_180011940 + 344))(0);
    v110 = 0;
    if ( !v109 )
      goto LABEL_232;
    v111 = v109;
    v112 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v113 = v231;
    if ( v231 )
      ++*v231;
    v114 = v108[8];
    if ( v114 )
    {
      v115 = *(_DWORD *)v114 + 1;
      *(_DWORD *)v114 = v115;
      if ( !v113 )
      {
        v116 = 0;
        *(_DWORD *)v114 = v115 - 1;
        if ( v115 != 1 )
          goto LABEL_401;
LABEL_400:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v114 + 8) + 48LL))(v114);
        goto LABEL_401;
      }
      v116 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v113, v114);
      v11 = (*v113)-- == 1;
      if ( !v11 )
        goto LABEL_398;
    }
    else
    {
      v116 = 0;
      if ( !v113 )
        goto LABEL_401;
      v11 = (*v113)-- == 1;
      if ( !v11 )
      {
LABEL_398:
        if ( !v114 )
          goto LABEL_401;
        goto LABEL_399;
      }
    }
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v113 + 1) + 48LL))(v113);
    if ( !v114 )
      goto LABEL_401;
LABEL_399:
    v11 = (*(_DWORD *)v114)-- == 1;
    if ( v11 )
      goto LABEL_400;
LABEL_401:
    v193 = *(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40);
    v194 = (_DWORD *)v108[11];
    v195 = v193;
    if ( v194 )
    {
      ++*v194;
      v195 = *(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40);
    }
    v196 = v195(2, 0);
    v197 = ((__int64 (__fastcall *)(__int64, __int64, _DWORD *, __int64))v193)(1, 2, v194, v196);
    v198 = v112(0, v116, 1, 0, v197, 0);
    if ( v198 )
    {
      v199 = v198;
      v215 = (_DWORD *)(*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v198);
      v11 = (*(_DWORD *)v199)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v199 + 8) + 48LL))(v199);
      if ( v215 )
      {
        v200 = (*(__int64 (**)(void))(qword_180011940 + 112))();
        if ( v200 )
        {
          while ( 1 )
          {
            v201 = v216;
            v216 = (_DWORD *)v200;
            if ( v201 )
            {
              v11 = (*v201)-- == 1;
              if ( v11 )
                (*(void (**)(void))(*((_QWORD *)v201 + 1) + 48LL))();
            }
            v202 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
            v203 = v108[12];
            if ( v203 )
            {
              ++*(_DWORD *)v203;
              v204 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v203, 1);
              v11 = (*(_DWORD *)v203)-- == 1;
              if ( v11 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v203 + 8) + 48LL))(v203);
            }
            else
            {
              v204 = 0;
            }
            v205 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            if ( v216 )
              ++*v216;
            v206 = v205(1, 1);
            v207 = v202(0, v204, 1, 0, v206, 0);
            v110 = 0;
            if ( !v207 )
              break;
            v208 = v207;
            v209 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 336))(v111, v207);
            v11 = (*(_DWORD *)v208)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v208 + 8) + 48LL))(v208);
            if ( v209 == -1 )
              goto LABEL_423;
            v200 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v215);
            if ( !v200 )
              goto LABEL_422;
          }
LABEL_232:
          LODWORD(v76) = 1;
          if ( !v110 )
            goto LABEL_442;
          goto LABEL_233;
        }
LABEL_422:
        if ( !(*(__int64 (**)(void))(qword_180011940 + 296))() )
        {
          v110 = v111;
          v210 = v215;
          if ( !v215 )
            goto LABEL_428;
LABEL_426:
          v11 = (*v210)-- == 1;
          if ( v11 )
            (*(void (**)(void))(*((_QWORD *)v210 + 1) + 48LL))();
          goto LABEL_428;
        }
      }
    }
LABEL_423:
    v11 = (*(_DWORD *)v111)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v111 + 8) + 48LL))(v111);
    v110 = 0;
    v210 = v215;
    if ( v215 )
      goto LABEL_426;
LABEL_428:
    v211 = v216;
    if ( !v216 )
      goto LABEL_232;
    v11 = (*v216)-- == 1;
    if ( !v11 )
      goto LABEL_232;
    (*(void (**)(void))(*((_QWORD *)v211 + 1) + 48LL))();
    LODWORD(v76) = 1;
    if ( !v110 )
      goto LABEL_442;
LABEL_233:
    v117 = v233;
    v233 = (_DWORD *)v110;
    if ( v117 )
    {
      v11 = (*v117)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v117 + 1) + 48LL))();
    }
    v118 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v119 = v221;
    if ( v221 )
      ++*v221;
    v120 = v6[10];
    if ( !v120 )
    {
      v121 = 0;
      if ( !v119 )
        goto LABEL_250;
      v11 = (*v119)-- == 1;
      if ( !v11 )
      {
LABEL_245:
        if ( !v120 )
          goto LABEL_250;
        goto LABEL_248;
      }
      goto LABEL_241;
    }
    ++*(_DWORD *)v120;
    if ( v119 )
    {
      v121 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v119, v120);
      v11 = (*v119)-- == 1;
      if ( !v11 )
        goto LABEL_245;
LABEL_241:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v119 + 1) + 48LL))(v119);
      if ( !v120 )
        goto LABEL_250;
      goto LABEL_248;
    }
    v121 = 0;
LABEL_248:
    v11 = (*(_DWORD *)v120)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v120 + 8) + 48LL))(v120);
LABEL_250:
    v122 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v233 )
      ++*v233;
    LODWORD(v76) = 1;
    v123 = v122(1, 1);
    v124 = v118(0, v121, 1, 0, v123, 0);
    if ( !v124 )
      goto LABEL_442;
    v125 = v234;
    v234 = (_DWORD *)v124;
    if ( v125 )
    {
      v11 = (*v125)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v125 + 1) + 48LL))();
    }
    v126 = v229;
    if ( v229 )
      ++*v229;
    v127 = v230;
    if ( v230 )
      ++*v230;
    v128 = qword_180011940;
    v129 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, __int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *))(qword_180011940 + 40);
    v130 = (_DWORD *)v6[11];
    if ( v130 )
    {
      ++*v130;
      v128 = qword_180011940;
    }
    v236 = v130;
    v131 = *(__int64 (__fastcall **)(char *, __int64))(v128 + 64);
    if ( v230 )
      ++*v230;
    if ( v228 )
      ++*v228;
    v132 = v131(v218, 6);
    if ( !v132 )
      goto LABEL_275;
    v133 = v132;
    v134 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v132);
    v11 = (*(_DWORD *)v133)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v133 + 8) + 48LL))(v133);
    if ( v134 == -1 )
    {
LABEL_275:
      v135 = 0;
      v136 = (_DWORD *)v6[12];
      if ( !v136 )
        goto LABEL_277;
LABEL_276:
      ++*v136;
      goto LABEL_277;
    }
    if ( v134 )
    {
      v135 = (_DWORD *)v6[3];
      if ( !v135 )
        goto LABEL_275;
    }
    else
    {
      v135 = (_DWORD *)v6[7];
      if ( !v135 )
        goto LABEL_275;
    }
    ++*v135;
    v136 = (_DWORD *)v6[12];
    if ( v136 )
      goto LABEL_276;
LABEL_277:
    v137 = v230;
    if ( v230 )
      ++*v230;
    v241 = v137;
    v242 = v136;
    v138 = (_DWORD *)v6[13];
    if ( v138 )
      ++*v138;
    v240 = v138;
    v235 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v139 = v6[1];
    v246 = v127;
    v245 = v126;
    v244 = v129;
    v243 = v135;
    if ( v139 )
    {
      ++*(_DWORD *)v139;
      v140 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v139, 1);
      v11 = (*(_DWORD *)v139)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v139 + 8) + 48LL))(v139);
    }
    else
    {
      v140 = 0;
    }
    v141 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
    v142 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v143 = v226;
    if ( v226 )
      ++*v226;
    v144 = v6[5];
    if ( v144 )
    {
      ++*(_DWORD *)v144;
      if ( !v143 )
      {
        v145 = 0;
LABEL_297:
        v11 = (*(_DWORD *)v144)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v144 + 8) + 48LL))(v144);
        goto LABEL_299;
      }
      v145 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v143, v144);
      v11 = (*v143)-- == 1;
      if ( v11 )
        goto LABEL_290;
    }
    else
    {
      v145 = 0;
      if ( !v143 )
        goto LABEL_299;
      v11 = (*v143)-- == 1;
      if ( v11 )
      {
LABEL_290:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v143 + 1) + 48LL))(v143);
        if ( v144 )
          goto LABEL_297;
        goto LABEL_299;
      }
    }
    if ( v144 )
      goto LABEL_297;
LABEL_299:
    v146 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v230 )
      ++*v230;
    v147 = (_DWORD *)v6[7];
    if ( v147 )
      ++*v147;
    v148 = v146(1, 2);
    v149 = v142(0, v145, 1, 0, v148, 0);
    v150 = 0;
    if ( v149 )
    {
      v151 = v149;
      v152 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v149);
      if ( v152 < 0 )
        goto LABEL_311;
      if ( v152 )
      {
        v150 = (_DWORD *)v151;
        goto LABEL_312;
      }
      v11 = (*(_DWORD *)v151)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v151 + 8) + 48LL))(v151);
      v150 = (_DWORD *)v6[7];
      if ( !v150 || (++*v150, (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v150) < 0) )
LABEL_311:
        v150 = 0;
    }
LABEL_312:
    v153 = v141(1, 1, v150);
    v154 = v235(0, v140, 1, 0, v153, 0);
    v155 = (_DWORD *)v6[14];
    if ( v155 )
      ++*v155;
    v156 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
    if ( v232 )
      ++*v232;
    if ( v227 )
      ++*v227;
    v157 = v156(v218, 6);
    if ( !v157 )
      goto LABEL_324;
    v158 = v157;
    v159 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v157);
    v11 = (*(_DWORD *)v158)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v158 + 8) + 48LL))(v158);
    if ( v159 == -1 )
    {
LABEL_324:
      v213 = 0;
      v161 = (_DWORD *)v6[15];
      if ( !v161 )
        goto LABEL_326;
LABEL_325:
      ++*v161;
      goto LABEL_326;
    }
    if ( v159 )
    {
      v160 = v232;
      if ( !v232 )
        goto LABEL_324;
    }
    else
    {
      v160 = (_DWORD *)v6[7];
      if ( !v160 )
        goto LABEL_324;
    }
    v213 = v160;
    ++*v160;
    v161 = (_DWORD *)v6[15];
    if ( v161 )
      goto LABEL_325;
LABEL_326:
    v162 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v163 = v6[1];
    v235 = (__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))v154;
    v239 = v155;
    v238 = v161;
    if ( v163 )
    {
      ++*(_DWORD *)v163;
      v164 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v218, v163, 1);
      v11 = (*(_DWORD *)v163)-- == 1;
      v165 = v164;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v163 + 8) + 48LL))(v163);
    }
    else
    {
      v165 = 0;
    }
    v237 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
    v166 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v167 = v227;
    if ( v227 )
      ++*v227;
    v168 = v6[5];
    if ( v168 )
    {
      ++*(_DWORD *)v168;
      if ( !v167 )
      {
        v169 = 0;
LABEL_343:
        v11 = (*(_DWORD *)v168)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v168 + 8) + 48LL))(v168);
        goto LABEL_345;
      }
      v169 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v167, v168);
      v11 = (*v167)-- == 1;
      if ( v11 )
        goto LABEL_336;
    }
    else
    {
      v169 = 0;
      if ( !v167 )
        goto LABEL_345;
      v11 = (*v167)-- == 1;
      if ( v11 )
      {
LABEL_336:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v167 + 1) + 48LL))(v167);
        if ( v168 )
          goto LABEL_343;
        goto LABEL_345;
      }
    }
    if ( v168 )
      goto LABEL_343;
LABEL_345:
    v170 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v232 )
      ++*v232;
    v171 = (_DWORD *)v6[7];
    if ( v171 )
      ++*v171;
    v172 = v170(1, 2);
    v173 = v166(0, v169, 1, 0, v172, 0);
    v174 = 0;
    v175 = v246;
    if ( v173 )
    {
      v176 = v173;
      v177 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v173);
      if ( v177 < 0 )
        goto LABEL_360;
      if ( v177 )
      {
        v174 = (_DWORD *)v176;
        goto LABEL_361;
      }
      v11 = (*(_DWORD *)v176)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v176 + 8) + 48LL))(v176);
      v174 = (_DWORD *)v6[7];
      if ( !v174 || (++*v174, (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v174) < 0) )
LABEL_360:
        v174 = 0;
    }
LABEL_361:
    v178 = v237(1, 1, v174);
    v179 = v162(0, v165, 1, 0, v178, 0);
    v180 = (_DWORD *)v6[16];
    if ( v180 )
      ++*v180;
    v181 = v233;
    if ( !v233 )
    {
      v184 = 0;
      v183 = v236;
      v185 = (_DWORD *)v6[17];
      if ( !v185 )
        goto LABEL_373;
LABEL_372:
      ++*v185;
      goto LABEL_373;
    }
    ++*v233;
    v182 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v181);
    v11 = (*v181)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v181 + 1) + 48LL))(v181);
    v183 = v236;
    if ( v182 != -1 )
    {
      if ( v182 )
      {
        v184 = v232;
        if ( v232 )
        {
LABEL_369:
          ++*v184;
          v185 = (_DWORD *)v6[17];
          if ( v185 )
            goto LABEL_372;
          goto LABEL_373;
        }
      }
      else
      {
        v184 = (_DWORD *)v6[7];
        if ( v184 )
          goto LABEL_369;
      }
    }
    v184 = 0;
    v185 = (_DWORD *)v6[17];
    if ( v185 )
      goto LABEL_372;
LABEL_373:
    v186 = v234;
    if ( v234 )
      ++*v234;
    v187 = (_DWORD *)v6[18];
    if ( v187 )
      ++*v187;
    v188 = v233;
    if ( v233 )
      ++*v233;
    v189 = v244(3, 8, v183, v243, v242, v241, v240, v235, v239, v213, v238, v179, v180, v184, v185, v186, v187, v188);
    v190 = v189;
    v191 = v245;
    if ( v245 && v175 && v189 )
    {
      v192 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 424))(v245, v175, v189);
      v11 = (*v191)-- == 1;
      if ( !v11 )
        goto LABEL_387;
    }
    else
    {
      v192 = -1;
      if ( !v245 )
        goto LABEL_387;
      v11 = (*v245)-- == 1;
      if ( !v11 )
        goto LABEL_387;
    }
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v191 + 1) + 48LL))(v191);
LABEL_387:
    if ( v175 )
    {
      v11 = (*v175)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v175 + 1) + 48LL))(v175);
    }
    if ( v190 )
    {
      v11 = (*(_DWORD *)v190)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v190 + 8) + 48LL))(v190);
    }
    v11 = v192 == 0;
    LODWORD(v76) = 1;
    if ( !v11 )
      goto LABEL_442;
  }
  LODWORD(v76) = 1;
  v212 = v217;
  v11 = (*v217)-- == 1;
  if ( v11 )
    goto LABEL_437;
LABEL_443:
  v13 = 1;
  if ( v76 )
    goto LABEL_444;
LABEL_446:
  v15 = v229;
  if ( v229 )
    ++*v229;
  v13 = 2;
  if ( !v15 )
    v13 = 1;
  v55 = v221;
  if ( v221 )
  {
LABEL_101:
    v11 = (*v55)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v55 + 1) + 48LL))();
  }
LABEL_103:
  v56 = v222;
  if ( v222 )
  {
    v11 = (*v222)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v56 + 1) + 48LL))();
  }
  v57 = v223;
  if ( v223 )
  {
    v11 = (*v223)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v57 + 1) + 48LL))();
  }
  v58 = v224;
  if ( v224 )
  {
    v11 = (*v224)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v58 + 1) + 48LL))();
  }
  v59 = v225;
  if ( v225 )
  {
    v11 = (*v225)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
  }
  v60 = v226;
  if ( v226 )
  {
    v11 = (*v226)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
  }
  v61 = v227;
  if ( v227 )
  {
    v11 = (*v227)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
  }
  v62 = v228;
  if ( v228 )
  {
    v11 = (*v228)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v62 + 1) + 48LL))();
  }
  v63 = v229;
  if ( v229 )
  {
    v11 = (*v229)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v63 + 1) + 48LL))();
  }
  v64 = v230;
  if ( v230 )
  {
    v11 = (*v230)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v64 + 1) + 48LL))();
  }
  v65 = v231;
  if ( v231 )
  {
    v11 = (*v231)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v65 + 1) + 48LL))();
  }
  v66 = v232;
  if ( v232 )
  {
    v11 = (*v232)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v66 + 1) + 48LL))();
  }
  v67 = v233;
  if ( v233 )
  {
    v11 = (*v233)-- == 1;
    if ( v11 )
    {
      (*(void (**)(void))(*((_QWORD *)v67 + 1) + 48LL))();
      v68 = v234;
      if ( !v234 )
        goto LABEL_140;
LABEL_139:
      v11 = (*v68)-- == 1;
      if ( !v11 )
        goto LABEL_140;
      (*(void (**)(void))(*((_QWORD *)v68 + 1) + 48LL))();
      if ( v13 != 1 )
        goto LABEL_147;
LABEL_141:
      (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
      return 0;
    }
  }
  v68 = v234;
  if ( v234 )
    goto LABEL_139;
LABEL_140:
  if ( v13 == 1 )
    goto LABEL_141;
LABEL_147:
  if ( !v15 )
  {
    v15 = *(_DWORD **)(qword_180011940 + 224);
    if ( v15 )
    {
      ++*v15;
      return v15;
    }
    return 0;
  }
  return v15;
}


// 0x180003220 CardMasterMergeLogic_apply_burn_step

void *__fastcall CardMasterMergeLogic_apply_burn_step(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // r14
  __int64 (__fastcall *v10)(__int64, __int64, __int64); // rbp
  _DWORD *v11; // rdi
  __int64 v12; // rsi
  __int64 v13; // rbx
  int v14; // r13d
  __int64 v15; // rax
  _QWORD *v16; // rsi
  __int64 v17; // rax
  _DWORD *v18; // rdi
  _DWORD *v19; // rcx
  int v20; // esi
  bool v21; // zf
  __int64 v22; // rsi
  int v23; // eax
  int v24; // edi
  _DWORD *v25; // rbx
  __int64 v26; // rdi
  __int64 v27; // rsi
  __int64 (__fastcall *v28)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v29; // rbx
  __int64 v30; // rsi
  __int64 v31; // rdi
  __int64 (__fastcall *v32)(__int64, __int64); // rax
  _DWORD *v33; // r8
  __int64 v34; // rax
  __int64 v35; // rax
  __int64 v36; // rdi
  int v37; // esi
  _DWORD *v38; // rcx
  __int64 (__fastcall *v39)(_DWORD *, __int64); // rax
  _DWORD *v40; // rcx
  __int64 v41; // rax
  __int64 v42; // rdi
  __int64 v43; // rbx
  _DWORD *v44; // rcx
  __int64 (__fastcall *v45)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v46)(_BYTE *, __int64, __int64, __int64); // r12
  _DWORD *v47; // rbx
  __int64 v48; // rdi
  __int64 v49; // rsi
  __int64 (__fastcall *v50)(__int64, __int64); // rax
  _DWORD *v51; // r8
  __int64 v52; // rax
  __int64 v53; // r14
  _DWORD *v54; // rsi
  __int64 v55; // rdi
  __int64 v56; // rbx
  __int64 v57; // rax
  __int64 v58; // rdi
  int v59; // eax
  int v60; // esi
  __int64 (__fastcall *v61)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v62; // rbx
  __int64 v63; // rdi
  __int64 v64; // rsi
  __int64 (__fastcall *v65)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbx
  __int64 v66; // rdi
  __int64 v67; // rsi
  __int64 v68; // rax
  __int64 (__fastcall *v69)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v70)(_BYTE *, _QWORD, __int64, __int64); // r12
  _DWORD *v71; // rbx
  __int64 v72; // rdi
  __int64 v73; // rsi
  __int64 (__fastcall *v74)(__int64, __int64); // rax
  _DWORD *v75; // r8
  _DWORD *v76; // r9
  __int64 v77; // rax
  __int64 v78; // r14
  _DWORD *v79; // rdi
  __int64 v80; // rsi
  __int64 v81; // rbx
  __int64 v82; // rax
  __int64 v83; // rdi
  __int64 v84; // rbx
  __int64 v85; // rax
  _DWORD *v86; // rbx
  __int64 v87; // rdi
  int v88; // edi
  __int64 v89; // rsi
  int v90; // edi
  __int64 (__fastcall *v91)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v92; // rbx
  __int64 v93; // rsi
  __int64 v94; // r14
  _DWORD *v95; // rcx
  _DWORD *v96; // rcx
  _DWORD *v97; // rcx
  _DWORD *v98; // rcx
  __int64 (__fastcall *v100)(__int64, __int64, __int64); // rbp
  _DWORD *v101; // rdi
  __int64 v102; // rbx
  __int64 v103; // rsi
  _DWORD *v104; // r9
  __int64 v105; // rax
  __int64 v106; // rax
  __int64 (__fastcall *v107)(_QWORD, __int64, __int64); // rbp
  _DWORD *v108; // rbx
  __int64 v109; // rsi
  __int64 v110; // rdi
  _BYTE v111[8]; // [rsp+30h] [rbp-88h] BYREF
  __int64 v112; // [rsp+38h] [rbp-80h]
  _QWORD *v113; // [rsp+48h] [rbp-70h]
  _DWORD *v114; // [rsp+50h] [rbp-68h] BYREF
  _DWORD *v115; // [rsp+58h] [rbp-60h]
  _DWORD *v116; // [rsp+60h] [rbp-58h]
  _DWORD *v117; // [rsp+68h] [rbp-50h]
  _DWORD *v118; // [rsp+70h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v111, 0, 72);
  v112 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v113 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v111, args, 3, &v114) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v115;
  if ( v115 )
    ++*v115;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v21 = (*v7)-- == 1;
    if ( v21 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v21 = (*(_DWORD *)v8)-- == 1;
    if ( !v21 )
      goto LABEL_15;
LABEL_32:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v21 = (*(_DWORD *)v8)-- == 1;
    if ( !v21 )
      goto LABEL_15;
    goto LABEL_32;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v21 = (*v7)-- == 1;
  if ( !v21 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v10 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v11 = v116;
  if ( v116 )
    ++*v116;
  v12 = v4[4];
  if ( !v12 )
  {
    v13 = 0;
    if ( !v11 )
      goto LABEL_26;
    v21 = (*v11)-- == 1;
    if ( v21 )
      goto LABEL_20;
LABEL_24:
    if ( !v12 )
      goto LABEL_26;
LABEL_25:
    v21 = (*(_DWORD *)v12)-- == 1;
    if ( !v21 )
      goto LABEL_26;
LABEL_34:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
    goto LABEL_26;
  }
  ++*(_DWORD *)v12;
  if ( !v11 )
  {
    v13 = 0;
    v21 = (*(_DWORD *)v12)-- == 1;
    if ( !v21 )
      goto LABEL_26;
    goto LABEL_34;
  }
  v13 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v11, v12);
  v21 = (*v11)-- == 1;
  if ( !v21 )
    goto LABEL_24;
LABEL_20:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v11 + 1) + 48LL))(v11);
  if ( v12 )
    goto LABEL_25;
LABEL_26:
  v14 = 1;
  v15 = v10(1, 1, v13);
  v16 = 0;
  v17 = v6(0, v9, 1, 0, v15, 0);
  if ( !v17 )
    goto LABEL_254;
  v18 = (_DWORD *)v17;
  v19 = v117;
  v117 = (_DWORD *)v17;
  if ( v19 )
  {
    v21 = (*v19)-- == 1;
    if ( v21 )
    {
      (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
      v18 = v117;
      if ( !v117 )
        goto LABEL_253;
    }
    else
    {
      v18 = v117;
      if ( !v117 )
        goto LABEL_253;
    }
  }
  ++*v18;
  v20 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v18);
  v21 = (*v18)-- == 1;
  if ( v21 )
  {
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v18 + 1) + 48LL))(v18);
    v21 = v20 == 0;
    if ( v20 < 0 )
      goto LABEL_253;
  }
  else
  {
    v21 = v20 == 0;
    if ( v20 < 0 )
      goto LABEL_253;
  }
  if ( v21 )
  {
    v22 = *(_QWORD *)(qword_180011940 + 232);
    if ( !v22 )
      goto LABEL_253;
  }
  else
  {
    v22 = *(_QWORD *)(qword_180011940 + 240);
    if ( !v22 )
      goto LABEL_253;
  }
  ++*(_DWORD *)v22;
  v23 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v22);
  if ( v23 < 0 )
    goto LABEL_253;
  if ( !v23 )
  {
    v21 = (*(_DWORD *)v22)-- == 1;
    if ( v21 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
    v28 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v29 = v117;
    if ( v117 )
      ++*v117;
    v30 = v4[3];
    if ( v30 )
    {
      ++*(_DWORD *)v30;
      if ( !v29 )
      {
        v31 = 0;
LABEL_71:
        v21 = (*(_DWORD *)v30)-- == 1;
        if ( v21 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
LABEL_73:
        v32 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        v33 = (_DWORD *)v4[5];
        if ( v33 )
          ++*v33;
        v34 = v32(1, 1);
        v16 = 0;
        v35 = v28(0, v31, 1, 0, v34, 0);
        if ( !v35 )
          goto LABEL_89;
        v36 = v35;
        v37 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v35);
        v21 = (*(_DWORD *)v36)-- == 1;
        if ( v21 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
        if ( v37 >= 0 )
        {
          if ( v37 )
          {
            v22 = *(_QWORD *)(qword_180011940 + 240);
            if ( !v22 )
              goto LABEL_88;
          }
          else
          {
            v22 = *(_QWORD *)(qword_180011940 + 232);
            if ( !v22 )
              goto LABEL_88;
          }
          ++*(_DWORD *)v22;
          if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v22) >= 0 )
            goto LABEL_46;
        }
LABEL_88:
        v16 = 0;
        goto LABEL_89;
      }
      v31 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v29, v30);
      v21 = (*v29)-- == 1;
      if ( v21 )
      {
LABEL_64:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v29 + 1) + 48LL))(v29);
        if ( !v30 )
          goto LABEL_73;
        goto LABEL_71;
      }
    }
    else
    {
      v31 = 0;
      if ( !v29 )
        goto LABEL_73;
      v21 = (*v29)-- == 1;
      if ( v21 )
        goto LABEL_64;
    }
    if ( !v30 )
      goto LABEL_73;
    goto LABEL_71;
  }
LABEL_46:
  v24 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v22);
  v21 = (*(_DWORD *)v22)-- == 1;
  if ( v21 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
  if ( v24 == -1 )
    goto LABEL_253;
  if ( v24 )
    goto LABEL_154;
  v25 = v117;
  if ( v117 )
    ++*v117;
  v26 = v4[5];
  if ( !v26 )
  {
    v27 = 0;
    if ( !v25 )
      goto LABEL_94;
    v21 = (*v25)-- == 1;
    if ( v21 )
    {
LABEL_55:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v25 + 1) + 48LL))(v25);
      if ( !v26 )
        goto LABEL_94;
      goto LABEL_92;
    }
LABEL_84:
    if ( !v26 )
      goto LABEL_94;
    goto LABEL_92;
  }
  ++*(_DWORD *)v26;
  if ( v25 )
  {
    v27 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v25, v26);
    v21 = (*v25)-- == 1;
    if ( v21 )
      goto LABEL_55;
    goto LABEL_84;
  }
  v27 = 0;
LABEL_92:
  v21 = (*(_DWORD *)v26)-- == 1;
  if ( v21 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
LABEL_94:
  v39 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
  v40 = (_DWORD *)v4[7];
  if ( v40 )
    ++*v40;
  v41 = v39(v40, 30);
  v42 = v41;
  if ( v27 && v41 )
  {
    v43 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v27, v41);
    v21 = (*(_DWORD *)v27)-- == 1;
    if ( v21 )
LABEL_102:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  }
  else
  {
    v43 = 0;
    if ( v27 )
    {
      v21 = (*(_DWORD *)v27)-- == 1;
      if ( v21 )
        goto LABEL_102;
    }
  }
  if ( v42 )
  {
    v21 = (*(_DWORD *)v42)-- == 1;
    if ( v21 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
  }
  if ( !v43 )
    goto LABEL_253;
  v44 = v118;
  v118 = (_DWORD *)v43;
  if ( v44 )
  {
    v21 = (*v44)-- == 1;
    if ( v21 )
      (*(void (**)(void))(*((_QWORD *)v44 + 1) + 48LL))();
  }
  v45 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v46 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64, __int64))(qword_180011940 + 64);
  v47 = v118;
  if ( v118 )
    ++*v118;
  v48 = v4[3];
  if ( !v48 )
  {
    v49 = 0;
    if ( !v47 )
      goto LABEL_124;
    v21 = (*v47)-- == 1;
    if ( v21 )
    {
LABEL_115:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v47 + 1) + 48LL))(v47);
      if ( !v48 )
        goto LABEL_124;
      goto LABEL_122;
    }
LABEL_119:
    if ( !v48 )
      goto LABEL_124;
    goto LABEL_122;
  }
  ++*(_DWORD *)v48;
  if ( v47 )
  {
    v49 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v47, v48);
    v21 = (*v47)-- == 1;
    if ( v21 )
      goto LABEL_115;
    goto LABEL_119;
  }
  v49 = 0;
LABEL_122:
  v21 = (*(_DWORD *)v48)-- == 1;
  if ( v21 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v48 + 8) + 48LL))(v48);
LABEL_124:
  v50 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v51 = (_DWORD *)v4[8];
  if ( v51 )
    ++*v51;
  v52 = v50(1, 1);
  v53 = v45(0, v49, 1, 0, v52, 0);
  v54 = v116;
  if ( v116 )
    ++*v116;
  v55 = v4[8];
  if ( !v55 )
  {
    v56 = 0;
    if ( !v54 )
      goto LABEL_140;
    v21 = (*v54)-- == 1;
    if ( v21 )
      goto LABEL_131;
LABEL_135:
    if ( !v55 )
      goto LABEL_140;
    goto LABEL_138;
  }
  ++*(_DWORD *)v55;
  if ( v54 )
  {
    v56 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v54, v55);
    v21 = (*v54)-- == 1;
    if ( v21 )
    {
LABEL_131:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v54 + 1) + 48LL))(v54);
      if ( !v55 )
        goto LABEL_140;
      goto LABEL_138;
    }
    goto LABEL_135;
  }
  v56 = 0;
LABEL_138:
  v21 = (*(_DWORD *)v55)-- == 1;
  if ( v21 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
LABEL_140:
  v57 = v46(v111, 3, v53, v56);
  v14 = 1;
  if ( !v57 )
    goto LABEL_253;
  v58 = v57;
  v59 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v57);
  if ( v59 < 0 )
    goto LABEL_253;
  if ( !v59 )
  {
    v21 = (*(_DWORD *)v58)-- == 1;
    if ( v21 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
    v69 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v70 = *(__int64 (__fastcall **)(_BYTE *, _QWORD, __int64, __int64))(qword_180011940 + 64);
    v71 = v118;
    if ( v118 )
      ++*v118;
    v72 = v4[3];
    if ( v72 )
    {
      ++*(_DWORD *)v72;
      if ( !v71 )
      {
        v73 = 0;
LABEL_179:
        v21 = (*(_DWORD *)v72)-- == 1;
        if ( v21 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
LABEL_181:
        v74 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        v75 = (_DWORD *)v4[9];
        if ( v75 )
          ++*v75;
        v76 = (_DWORD *)v4[10];
        if ( v76 )
          ++*v76;
        v77 = v74(1, 2);
        v78 = v69(0, v73, 1, 0, v77, 0);
        v79 = v114;
        if ( v114 )
          ++*v114;
        v80 = v4[11];
        if ( v80 )
        {
          ++*(_DWORD *)v80;
          if ( !v79 )
          {
            v81 = 0;
LABEL_197:
            v21 = (*(_DWORD *)v80)-- == 1;
            if ( v21 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v80 + 8) + 48LL))(v80);
LABEL_199:
            v16 = 0;
            v82 = v70(v111, 0, v78, v81);
            if ( v82 )
            {
              v58 = v82;
              if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v82) >= 0 )
                goto LABEL_143;
              goto LABEL_88;
            }
LABEL_89:
            v14 = 1;
            v38 = v114;
            if ( !v114 )
              goto LABEL_257;
            goto LABEL_255;
          }
          v81 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v79, v80);
          v21 = (*v79)-- == 1;
          if ( v21 )
          {
LABEL_190:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v79 + 1) + 48LL))(v79);
            if ( !v80 )
              goto LABEL_199;
            goto LABEL_197;
          }
        }
        else
        {
          v81 = 0;
          if ( !v79 )
            goto LABEL_199;
          v21 = (*v79)-- == 1;
          if ( v21 )
            goto LABEL_190;
        }
        if ( !v80 )
          goto LABEL_199;
        goto LABEL_197;
      }
      v73 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v71, v72);
      v21 = (*v71)-- == 1;
      if ( v21 )
      {
LABEL_168:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v71 + 1) + 48LL))(v71);
        if ( !v72 )
          goto LABEL_181;
        goto LABEL_179;
      }
    }
    else
    {
      v73 = 0;
      if ( !v71 )
        goto LABEL_181;
      v21 = (*v71)-- == 1;
      if ( v21 )
        goto LABEL_168;
    }
    if ( !v72 )
      goto LABEL_181;
    goto LABEL_179;
  }
LABEL_143:
  v60 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v58);
  v21 = (*(_DWORD *)v58)-- == 1;
  if ( v21 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
  if ( v60 == -1 )
    goto LABEL_253;
  if ( !v60 )
  {
    v61 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
    v62 = v117;
    if ( v117 )
      ++*v117;
    v63 = v4[5];
    if ( v63 )
    {
      ++*(_DWORD *)v63;
      if ( !v62 )
      {
        v64 = 0;
LABEL_203:
        v21 = (*(_DWORD *)v63)-- == 1;
        if ( v21 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
LABEL_205:
        v83 = v4[12];
        if ( v83 )
        {
          ++*(_DWORD *)v83;
          if ( !v64 )
          {
            v84 = 0;
LABEL_215:
            v21 = (*(_DWORD *)v83)-- == 1;
            if ( v21 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v83 + 8) + 48LL))(v83);
LABEL_217:
            v16 = 0;
            v85 = v61(0, v84, 0, 0, 0, 0);
            if ( !v85 )
              goto LABEL_254;
            v21 = (*(_DWORD *)v85)-- == 1;
            if ( v21 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v85 + 8) + 48LL))(v85);
            v86 = v117;
            if ( v117 )
              ++*v117;
            v87 = v4[5];
            if ( v87 )
            {
              ++*(_DWORD *)v87;
              if ( !v86 )
              {
                v16 = 0;
                goto LABEL_232;
              }
              v16 = (_QWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v86, v87);
              v21 = (*v86)-- == 1;
              if ( v21 )
                goto LABEL_225;
            }
            else
            {
              v16 = 0;
              if ( !v86 )
                goto LABEL_254;
              v21 = (*v86)-- == 1;
              if ( v21 )
              {
LABEL_225:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v86 + 1) + 48LL))(v86);
                if ( !v87 )
                  goto LABEL_234;
                goto LABEL_232;
              }
            }
            if ( !v87 )
            {
LABEL_234:
              if ( !v16 )
                goto LABEL_253;
              v88 = (*(__int64 (__fastcall **)(_QWORD *))(qword_180011940 + 408))(v16);
              v21 = (*(_DWORD *)v16)-- == 1;
              if ( v21 )
                (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
              if ( v88 < 0 )
                goto LABEL_253;
              if ( v88 )
              {
                v89 = *(_QWORD *)(qword_180011940 + 240);
                if ( !v89 )
                  goto LABEL_253;
LABEL_242:
                ++*(_DWORD *)v89;
                v90 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v89);
                v21 = (*(_DWORD *)v89)-- == 1;
                if ( v21 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v89 + 8) + 48LL))(v89);
                if ( v90 == -1 )
                  goto LABEL_253;
                if ( !v90 )
                {
LABEL_303:
                  v107 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64))(qword_180011940 + 40);
                  v108 = v116;
                  if ( v116 )
                    ++*v116;
                  v109 = v4[4];
                  if ( v109 )
                  {
                    ++*(_DWORD *)v109;
                    if ( !v108 )
                    {
                      v110 = 0;
                      goto LABEL_315;
                    }
                    v110 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v108, v109);
                    v21 = (*v108)-- == 1;
                    if ( v21 )
                      goto LABEL_308;
                  }
                  else
                  {
                    v110 = 0;
                    if ( !v108 )
                    {
LABEL_317:
                      v68 = v107(0, 1, v110);
                      goto LABEL_159;
                    }
                    v21 = (*v108)-- == 1;
                    if ( v21 )
                    {
LABEL_308:
                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v108 + 1) + 48LL))(v108);
                      if ( !v109 )
                        goto LABEL_317;
LABEL_315:
                      v21 = (*(_DWORD *)v109)-- == 1;
                      if ( v21 )
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v109 + 8) + 48LL))(v109);
                      goto LABEL_317;
                    }
                  }
                  if ( !v109 )
                    goto LABEL_317;
                  goto LABEL_315;
                }
                v91 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                v92 = v115;
                if ( v115 )
                  ++*v115;
                v93 = v4[12];
                if ( v93 )
                {
                  ++*(_DWORD *)v93;
                  if ( !v92 )
                  {
                    v94 = 0;
LABEL_282:
                    v21 = (*(_DWORD *)v93)-- == 1;
                    if ( v21 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v93 + 8) + 48LL))(v93);
LABEL_284:
                    v100 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                    v101 = v116;
                    if ( v116 )
                      ++*v116;
                    v102 = v4[4];
                    if ( v102 )
                    {
                      ++*(_DWORD *)v102;
                      if ( !v101 )
                      {
                        v103 = 0;
                        goto LABEL_296;
                      }
                      v103 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v101, v102);
                      v21 = (*v101)-- == 1;
                      if ( v21 )
                        goto LABEL_289;
                    }
                    else
                    {
                      v103 = 0;
                      if ( !v101 )
                      {
LABEL_298:
                        v104 = (_DWORD *)v4[13];
                        if ( v104 )
                          ++*v104;
                        v14 = 1;
                        v105 = v100(1, 2, v103);
                        v16 = 0;
                        v106 = v91(0, v94, 1, 0, v105, 0);
                        if ( !v106 )
                        {
LABEL_254:
                          v38 = v114;
                          if ( !v114 )
                            goto LABEL_257;
                          goto LABEL_255;
                        }
                        v21 = (*(_DWORD *)v106)-- == 1;
                        if ( v21 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v106 + 8) + 48LL))(v106);
                        goto LABEL_303;
                      }
                      v21 = (*v101)-- == 1;
                      if ( v21 )
                      {
LABEL_289:
                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v101 + 1) + 48LL))(v101);
                        if ( !v102 )
                          goto LABEL_298;
LABEL_296:
                        v21 = (*(_DWORD *)v102)-- == 1;
                        if ( v21 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v102 + 8) + 48LL))(v102);
                        goto LABEL_298;
                      }
                    }
                    if ( !v102 )
                      goto LABEL_298;
                    goto LABEL_296;
                  }
                  v94 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v92, v93);
                  v21 = (*v92)-- == 1;
                  if ( v21 )
                  {
LABEL_251:
                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v92 + 1) + 48LL))(v92);
                    if ( !v93 )
                      goto LABEL_284;
                    goto LABEL_282;
                  }
                }
                else
                {
                  v94 = 0;
                  if ( !v92 )
                    goto LABEL_284;
                  v21 = (*v92)-- == 1;
                  if ( v21 )
                    goto LABEL_251;
                }
                if ( !v93 )
                  goto LABEL_284;
                goto LABEL_282;
              }
              v89 = *(_QWORD *)(qword_180011940 + 232);
              if ( v89 )
                goto LABEL_242;
LABEL_253:
              v16 = 0;
              goto LABEL_254;
            }
LABEL_232:
            v21 = (*(_DWORD *)v87)-- == 1;
            if ( v21 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v87 + 8) + 48LL))(v87);
            goto LABEL_234;
          }
          v84 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v64, v83);
          v21 = (*(_DWORD *)v64)-- == 1;
          if ( v21 )
          {
LABEL_208:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v64 + 8) + 48LL))(v64);
            if ( !v83 )
              goto LABEL_217;
            goto LABEL_215;
          }
        }
        else
        {
          v84 = 0;
          if ( !v64 )
            goto LABEL_217;
          v21 = (*(_DWORD *)v64)-- == 1;
          if ( v21 )
            goto LABEL_208;
        }
        if ( !v83 )
          goto LABEL_217;
        goto LABEL_215;
      }
      v64 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v62, v63);
      v21 = (*v62)-- == 1;
      if ( v21 )
      {
LABEL_152:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v62 + 1) + 48LL))(v62);
        if ( !v63 )
          goto LABEL_205;
        goto LABEL_203;
      }
    }
    else
    {
      v64 = 0;
      if ( !v62 )
        goto LABEL_205;
      v21 = (*v62)-- == 1;
      if ( v21 )
        goto LABEL_152;
    }
    if ( !v63 )
      goto LABEL_205;
    goto LABEL_203;
  }
LABEL_154:
  v65 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
  v66 = v4[6];
  if ( v66 )
  {
    ++*(_DWORD *)v66;
    v67 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v111, v66, 1);
    v21 = (*(_DWORD *)v66)-- == 1;
    if ( v21 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
  }
  else
  {
    v67 = 0;
  }
  v68 = v65(0, v67, 0, 0, 0, 0);
LABEL_159:
  v16 = (_QWORD *)v68;
  v14 = 2 - (v68 == 0);
  v38 = v114;
  if ( !v114 )
    goto LABEL_257;
LABEL_255:
  v21 = (*v38)-- == 1;
  if ( v21 )
    (*(void (**)(void))(*((_QWORD *)v38 + 1) + 48LL))();
LABEL_257:
  v95 = v115;
  if ( v115 )
  {
    v21 = (*v115)-- == 1;
    if ( v21 )
      (*(void (**)(void))(*((_QWORD *)v95 + 1) + 48LL))();
  }
  v96 = v116;
  if ( v116 )
  {
    v21 = (*v116)-- == 1;
    if ( v21 )
      (*(void (**)(void))(*((_QWORD *)v96 + 1) + 48LL))();
  }
  v97 = v117;
  if ( v117 && (v21 = *v117 == 1, --*v117, v21) )
  {
    (*(void (**)(void))(*((_QWORD *)v97 + 1) + 48LL))();
    v98 = v118;
    if ( !v118 )
      goto LABEL_267;
  }
  else
  {
    v98 = v118;
    if ( !v118 )
      goto LABEL_267;
  }
  v21 = (*v98)-- == 1;
  if ( v21 )
  {
    (*(void (**)(void))(*((_QWORD *)v98 + 1) + 48LL))();
    if ( v14 == 1 )
      goto LABEL_268;
    goto LABEL_274;
  }
LABEL_267:
  if ( v14 == 1 )
  {
LABEL_268:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_274:
  if ( v16 )
    return v16;
  v16 = *(_QWORD **)(qword_180011940 + 224);
  if ( v16 )
  {
    ++*(_DWORD *)v16;
    return v16;
  }
  return 0;
}


// 0x180003ff0 CardMasterMergeLogic_get_adjacent_cell_ids

void *__fastcall CardMasterMergeLogic_get_adjacent_cell_ids(void *frame, void *args)
{
  __int64 v4; // r13
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v7; // rsi
  __int64 *v8; // r13
  _DWORD *v9; // rbx
  __int64 v10; // rdi
  __int64 v11; // r14
  bool v12; // zf
  __int64 v13; // rax
  _DWORD *v14; // rdx
  __int64 v15; // r14
  _DWORD *v16; // rsi
  __int64 v17; // rdi
  __int64 v18; // rbx
  __int64 v19; // rax
  int v20; // r15d
  _DWORD *v21; // rcx
  __int64 (__fastcall *v22)(_DWORD *, _DWORD *, __int64); // rax
  __int64 (__fastcall *v23)(_BYTE *, __int64, __int64); // rsi
  _DWORD *v24; // rcx
  _DWORD *v25; // rdx
  __int64 v26; // rax
  _DWORD *v27; // r9
  __int64 v28; // rax
  __int64 v29; // rsi
  int v30; // r12d
  __int64 (__fastcall *v31)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v32; // rdi
  _DWORD *v33; // rsi
  __int64 v34; // rbx
  __int64 v35; // r14
  __int64 v36; // rax
  _DWORD *v37; // rcx
  __int64 (__fastcall *v38)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v39; // rsi
  _DWORD *v40; // rbx
  __int64 v41; // rdi
  __int64 v42; // r14
  _DWORD *v43; // rdx
  __int64 v44; // rax
  _DWORD *v45; // rcx
  __int64 (__fastcall *v46)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v47; // rsi
  _DWORD *v48; // rbx
  __int64 v49; // rdi
  __int64 v50; // r14
  __int64 v51; // rax
  _DWORD *v52; // rdx
  __int64 v53; // rax
  _DWORD *v54; // rcx
  __int64 (__fastcall *v55)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v56; // rcx
  _DWORD *v57; // rdx
  __int64 v58; // rax
  _DWORD *v59; // rcx
  __int64 (__fastcall *v60)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v61; // rsi
  _DWORD *v62; // rbx
  __int64 v63; // rdi
  __int64 v64; // r14
  __int64 v65; // rax
  _DWORD *v66; // rcx
  __int64 (__fastcall *v67)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v68; // rcx
  _DWORD *v69; // rdx
  __int64 v70; // rax
  _DWORD *v71; // rcx
  __int64 (__fastcall *v72)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v73; // rsi
  _DWORD *v74; // rbx
  __int64 v75; // rdi
  __int64 v76; // r14
  __int64 v77; // rax
  _DWORD *v78; // rdx
  __int64 v79; // rax
  _DWORD *v80; // rcx
  __int64 (__fastcall *v81)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v82; // rsi
  _DWORD *v83; // rbx
  __int64 v84; // rdi
  __int64 v85; // r14
  __int64 v86; // rax
  __int64 v87; // rax
  _DWORD *v88; // rcx
  __int64 (__fastcall *v89)(_DWORD *, __int64, __int64); // rbp
  _DWORD *v90; // rsi
  _DWORD *v91; // rbx
  __int64 v92; // rdi
  __int64 v93; // r14
  __int64 v94; // rax
  _DWORD *v95; // rdx
  _DWORD *v96; // rcx
  __int64 (__fastcall *v97)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v98; // rcx
  _DWORD *v99; // rdx
  __int64 v100; // rax
  _DWORD *v101; // rcx
  __int64 (__fastcall *v102)(__int64, __int64); // rax
  _DWORD *v103; // rsi
  _DWORD *v104; // rcx
  _DWORD *v105; // rcx
  _DWORD *v106; // rcx
  _DWORD *v107; // rcx
  _DWORD *v108; // rcx
  _DWORD *v109; // rcx
  _DWORD *v110; // rcx
  _DWORD *v111; // rcx
  _DWORD *v112; // rcx
  _BYTE v114[8]; // [rsp+40h] [rbp-A8h] BYREF
  __int64 v115; // [rsp+48h] [rbp-A0h]
  __int64 v116; // [rsp+58h] [rbp-90h]
  _DWORD *v117; // [rsp+60h] [rbp-88h] BYREF
  _DWORD *v118; // [rsp+68h] [rbp-80h]
  _DWORD *v119; // [rsp+70h] [rbp-78h]
  _DWORD *v120; // [rsp+78h] [rbp-70h]
  _DWORD *v121; // [rsp+80h] [rbp-68h]
  _DWORD *v122; // [rsp+88h] [rbp-60h]
  _DWORD *v123; // [rsp+90h] [rbp-58h]
  _DWORD *v124; // [rsp+98h] [rbp-50h]
  _DWORD *v125; // [rsp+A0h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v114, 0, 104);
  v115 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v116 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v114, args, 2, &v117) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
  v7 = v118;
  if ( v118 )
    ++*v118;
  v8 = (__int64 *)(v4 + 24);
  v9 = v117;
  if ( v117 )
    ++*v117;
  v10 = *v8;
  if ( !*v8 )
  {
    v11 = 0;
    if ( !v9 )
      goto LABEL_17;
    v12 = (*v9)-- == 1;
    if ( v12 )
      goto LABEL_11;
LABEL_15:
    if ( !v10 )
      goto LABEL_17;
LABEL_16:
    v12 = (*(_DWORD *)v10)-- == 1;
    if ( !v12 )
      goto LABEL_17;
LABEL_45:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
    goto LABEL_17;
  }
  ++*(_DWORD *)v10;
  if ( !v9 )
  {
    v11 = 0;
    v12 = (*(_DWORD *)v10)-- == 1;
    if ( !v12 )
      goto LABEL_17;
    goto LABEL_45;
  }
  v11 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v9, v10);
  v12 = (*v9)-- == 1;
  if ( !v12 )
    goto LABEL_15;
LABEL_11:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9);
  if ( v10 )
    goto LABEL_16;
LABEL_17:
  v13 = v6(v7, v11, 7);
  v14 = (_DWORD *)v8[1];
  if ( v14 )
    ++*v14;
  v15 = v6((_DWORD *)v13, (__int64)v14, 36);
  v16 = v117;
  if ( v117 )
    ++*v117;
  v17 = *v8;
  if ( *v8 )
  {
    ++*(_DWORD *)v17;
    if ( !v16 )
    {
      v18 = 0;
      v12 = (*(_DWORD *)v17)-- == 1;
      if ( !v12 )
        goto LABEL_30;
      goto LABEL_47;
    }
    v18 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v16, v17);
    v12 = (*v16)-- == 1;
    if ( v12 )
      goto LABEL_24;
  }
  else
  {
    v18 = 0;
    if ( !v16 )
      goto LABEL_30;
    v12 = (*v16)-- == 1;
    if ( v12 )
    {
LABEL_24:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v16 + 1) + 48LL))(v16);
      if ( !v17 )
        goto LABEL_30;
LABEL_29:
      v12 = (*(_DWORD *)v17)-- == 1;
      if ( !v12 )
        goto LABEL_30;
LABEL_47:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
      goto LABEL_30;
    }
  }
  if ( v17 )
    goto LABEL_29;
LABEL_30:
  v19 = v6((_DWORD *)v15, v18, 12);
  v20 = 1;
  if ( !v19 )
    goto LABEL_237;
  v21 = v119;
  v119 = (_DWORD *)v19;
  if ( v21 )
  {
    v12 = (*v21)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v21 + 1) + 48LL))();
  }
  v22 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 32);
  v23 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 64);
  v24 = v119;
  if ( v119 )
    ++*v119;
  v25 = (_DWORD *)v8[2];
  if ( v25 )
    ++*v25;
  v26 = v22(v24, v25, 34);
  v27 = (_DWORD *)v8[1];
  if ( v27 )
    ++*v27;
  v28 = v23(v114, 2, v26);
  if ( !v28 )
    goto LABEL_237;
  v29 = v28;
  v30 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
  v12 = (*(_DWORD *)v29)-- == 1;
  if ( v12 )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
    if ( v30 == -1 )
      goto LABEL_237;
  }
  else if ( v30 == -1 )
  {
    goto LABEL_237;
  }
  v31 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
  v32 = v118;
  if ( v118 )
    ++*v118;
  v33 = v117;
  if ( v117 )
    ++*v117;
  v34 = *v8;
  if ( !*v8 )
  {
    v35 = 0;
    if ( !v33 )
      goto LABEL_62;
    v12 = (*v33)-- == 1;
    if ( v12 )
      goto LABEL_56;
LABEL_60:
    if ( !v34 )
      goto LABEL_62;
LABEL_61:
    v12 = (*(_DWORD *)v34)-- == 1;
    if ( !v12 )
      goto LABEL_62;
LABEL_92:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v34 + 8) + 48LL))(v34);
    goto LABEL_62;
  }
  ++*(_DWORD *)v34;
  if ( !v33 )
  {
    v35 = 0;
    v12 = (*(_DWORD *)v34)-- == 1;
    if ( !v12 )
      goto LABEL_62;
    goto LABEL_92;
  }
  v35 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v33, v34);
  v12 = (*v33)-- == 1;
  if ( !v12 )
    goto LABEL_60;
LABEL_56:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v33 + 1) + 48LL))(v33);
  if ( v34 )
    goto LABEL_61;
LABEL_62:
  v36 = v31(v32, v35, 36);
  if ( !v30 )
  {
    v43 = (_DWORD *)v8[1];
    if ( v43 )
      ++*v43;
    v44 = v31((_DWORD *)v36, (__int64)v43, 36);
    if ( !v44 )
      goto LABEL_237;
    v45 = v120;
    v120 = (_DWORD *)v44;
    if ( v45 )
    {
      v12 = (*v45)-- == 1;
      if ( v12 )
        (*(void (**)(void))(*((_QWORD *)v45 + 1) + 48LL))();
    }
    v46 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
    v47 = v118;
    if ( v118 )
      ++*v118;
    v48 = v117;
    if ( v117 )
      ++*v117;
    v49 = *v8;
    if ( *v8 )
    {
      ++*(_DWORD *)v49;
      if ( !v48 )
      {
        v50 = 0;
LABEL_132:
        v12 = (*(_DWORD *)v49)-- == 1;
        if ( v12 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
LABEL_134:
        v65 = v46(v47, v50, 36);
        if ( !v65 )
          goto LABEL_237;
        v66 = v121;
        v121 = (_DWORD *)v65;
        if ( v66 )
        {
          v12 = (*v66)-- == 1;
          if ( v12 )
            (*(void (**)(void))(*((_QWORD *)v66 + 1) + 48LL))();
        }
        v67 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 32);
        v68 = v118;
        if ( v118 )
          ++*v118;
        v69 = (_DWORD *)v8[1];
        if ( v69 )
          ++*v69;
        v70 = v67(v68, v69, 7);
        if ( !v70 )
          goto LABEL_237;
        v71 = v122;
        v122 = (_DWORD *)v70;
        if ( v71 )
        {
          v12 = (*v71)-- == 1;
          if ( v12 )
            (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
        }
        v72 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
        v73 = v118;
        if ( v118 )
          ++*v118;
        v74 = v117;
        if ( v117 )
          ++*v117;
        v75 = *v8;
        if ( *v8 )
        {
          ++*(_DWORD *)v75;
          if ( !v74 )
          {
            v76 = 0;
LABEL_187:
            v12 = (*(_DWORD *)v75)-- == 1;
            if ( v12 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v75 + 8) + 48LL))(v75);
LABEL_189:
            v87 = v72(v73, v76, 7);
            if ( !v87 )
              goto LABEL_237;
            v88 = v123;
            v123 = (_DWORD *)v87;
            if ( v88 )
            {
              v12 = (*v88)-- == 1;
              if ( v12 )
                (*(void (**)(void))(*((_QWORD *)v88 + 1) + 48LL))();
            }
            v89 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
            v90 = v118;
            if ( v118 )
              ++*v118;
            v91 = v117;
            if ( v117 )
              ++*v117;
            v92 = *v8;
            if ( *v8 )
            {
              ++*(_DWORD *)v92;
              if ( !v91 )
              {
                v93 = 0;
LABEL_207:
                v12 = (*(_DWORD *)v92)-- == 1;
                if ( v12 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v92 + 8) + 48LL))(v92);
LABEL_209:
                v94 = v89(v90, v93, 7);
                v95 = (_DWORD *)v8[1];
                if ( v95 )
                  ++*v95;
                v86 = v89((_DWORD *)v94, (__int64)v95, 36);
                if ( v86 )
                  goto LABEL_212;
LABEL_237:
                v103 = 0;
                v104 = v117;
                if ( !v117 )
                  goto LABEL_239;
                goto LABEL_238;
              }
              v93 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v91, v92);
              v12 = (*v91)-- == 1;
              if ( v12 )
              {
LABEL_200:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v91 + 1) + 48LL))(v91);
                if ( !v92 )
                  goto LABEL_209;
                goto LABEL_207;
              }
            }
            else
            {
              v93 = 0;
              if ( !v91 )
                goto LABEL_209;
              v12 = (*v91)-- == 1;
              if ( v12 )
                goto LABEL_200;
            }
            if ( !v92 )
              goto LABEL_209;
            goto LABEL_207;
          }
          v76 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v74, v75);
          v12 = (*v74)-- == 1;
          if ( v12 )
          {
LABEL_153:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v74 + 1) + 48LL))(v74);
            if ( !v75 )
              goto LABEL_189;
            goto LABEL_187;
          }
        }
        else
        {
          v76 = 0;
          if ( !v74 )
            goto LABEL_189;
          v12 = (*v74)-- == 1;
          if ( v12 )
            goto LABEL_153;
        }
        if ( !v75 )
          goto LABEL_189;
        goto LABEL_187;
      }
      v50 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v48, v49);
      v12 = (*v48)-- == 1;
      if ( v12 )
      {
LABEL_89:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v48 + 1) + 48LL))(v48);
        if ( !v49 )
          goto LABEL_134;
        goto LABEL_132;
      }
    }
    else
    {
      v50 = 0;
      if ( !v48 )
        goto LABEL_134;
      v12 = (*v48)-- == 1;
      if ( v12 )
        goto LABEL_89;
    }
    if ( !v49 )
      goto LABEL_134;
    goto LABEL_132;
  }
  if ( !v36 )
    goto LABEL_237;
  v37 = v120;
  v120 = (_DWORD *)v36;
  if ( v37 )
  {
    v12 = (*v37)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v37 + 1) + 48LL))();
  }
  v38 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
  v39 = v118;
  if ( v118 )
    ++*v118;
  v40 = v117;
  if ( v117 )
    ++*v117;
  v41 = *v8;
  if ( !*v8 )
  {
    v42 = 0;
    if ( !v40 )
      goto LABEL_100;
    v12 = (*v40)-- == 1;
    if ( v12 )
    {
LABEL_74:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
      if ( !v41 )
        goto LABEL_100;
      goto LABEL_98;
    }
LABEL_95:
    if ( !v41 )
      goto LABEL_100;
    goto LABEL_98;
  }
  ++*(_DWORD *)v41;
  if ( v40 )
  {
    v42 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v40, v41);
    v12 = (*v40)-- == 1;
    if ( v12 )
      goto LABEL_74;
    goto LABEL_95;
  }
  v42 = 0;
LABEL_98:
  v12 = (*(_DWORD *)v41)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
LABEL_100:
  v51 = v38(v39, v42, 36);
  v52 = (_DWORD *)v8[1];
  if ( v52 )
    ++*v52;
  v53 = v38((_DWORD *)v51, (__int64)v52, 7);
  if ( !v53 )
    goto LABEL_237;
  v54 = v121;
  v121 = (_DWORD *)v53;
  if ( v54 )
  {
    v12 = (*v54)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v54 + 1) + 48LL))();
  }
  v55 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 32);
  v56 = v118;
  if ( v118 )
    ++*v118;
  v57 = (_DWORD *)v8[1];
  if ( v57 )
    ++*v57;
  v58 = v55(v56, v57, 7);
  if ( !v58 )
    goto LABEL_237;
  v59 = v122;
  v122 = (_DWORD *)v58;
  if ( v59 )
  {
    v12 = (*v59)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
  }
  v60 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
  v61 = v118;
  if ( v118 )
    ++*v118;
  v62 = v117;
  if ( v117 )
    ++*v117;
  v63 = *v8;
  if ( !*v8 )
  {
    v64 = 0;
    if ( !v62 )
      goto LABEL_158;
    v12 = (*v62)-- == 1;
    if ( v12 )
    {
LABEL_121:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v62 + 1) + 48LL))(v62);
      if ( !v63 )
        goto LABEL_158;
      goto LABEL_156;
    }
LABEL_129:
    if ( !v63 )
      goto LABEL_158;
    goto LABEL_156;
  }
  ++*(_DWORD *)v63;
  if ( v62 )
  {
    v64 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v62, v63);
    v12 = (*v62)-- == 1;
    if ( v12 )
      goto LABEL_121;
    goto LABEL_129;
  }
  v64 = 0;
LABEL_156:
  v12 = (*(_DWORD *)v63)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
LABEL_158:
  v77 = v60(v61, v64, 7);
  v78 = (_DWORD *)v8[1];
  if ( v78 )
    ++*v78;
  v79 = v60((_DWORD *)v77, (__int64)v78, 7);
  if ( !v79 )
    goto LABEL_237;
  v80 = v123;
  v123 = (_DWORD *)v79;
  if ( v80 )
  {
    v12 = (*v80)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v80 + 1) + 48LL))();
  }
  v81 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 32);
  v82 = v118;
  if ( v118 )
    ++*v118;
  v83 = v117;
  if ( v117 )
    ++*v117;
  v84 = *v8;
  if ( !*v8 )
  {
    v85 = 0;
    if ( !v83 )
      goto LABEL_184;
    v12 = (*v83)-- == 1;
    if ( v12 )
    {
LABEL_171:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v83 + 1) + 48LL))(v83);
      if ( !v84 )
        goto LABEL_184;
      goto LABEL_182;
    }
LABEL_175:
    if ( !v84 )
      goto LABEL_184;
    goto LABEL_182;
  }
  ++*(_DWORD *)v84;
  if ( v83 )
  {
    v85 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v83, v84);
    v12 = (*v83)-- == 1;
    if ( v12 )
      goto LABEL_171;
    goto LABEL_175;
  }
  v85 = 0;
LABEL_182:
  v12 = (*(_DWORD *)v84)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v84 + 8) + 48LL))(v84);
LABEL_184:
  v86 = v81(v82, v85, 7);
  if ( !v86 )
    goto LABEL_237;
LABEL_212:
  v96 = v124;
  v124 = (_DWORD *)v86;
  if ( v96 )
  {
    v12 = (*v96)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v96 + 1) + 48LL))();
  }
  v97 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 32);
  v98 = v118;
  if ( v118 )
    ++*v118;
  v99 = (_DWORD *)v8[1];
  if ( v99 )
    ++*v99;
  v100 = v97(v98, v99, 36);
  if ( !v100 )
    goto LABEL_237;
  v101 = v125;
  v125 = (_DWORD *)v100;
  if ( v101 )
  {
    v12 = (*v101)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v101 + 1) + 48LL))();
  }
  v102 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v120 )
    ++*v120;
  if ( v121 )
    ++*v121;
  if ( v122 )
    ++*v122;
  if ( v123 )
    ++*v123;
  if ( v124 )
    ++*v124;
  if ( v125 )
    ++*v125;
  v103 = (_DWORD *)v102(2, 6);
  v20 = 2 - (v103 == 0);
  v104 = v117;
  if ( !v117 )
  {
LABEL_239:
    v105 = v118;
    if ( !v118 )
      goto LABEL_244;
    goto LABEL_240;
  }
LABEL_238:
  v12 = (*v104)-- == 1;
  if ( !v12 )
    goto LABEL_239;
  (*(void (**)(void))(*((_QWORD *)v104 + 1) + 48LL))();
  v105 = v118;
  if ( !v118 )
  {
LABEL_244:
    v106 = v119;
    if ( !v119 )
      goto LABEL_247;
    goto LABEL_245;
  }
LABEL_240:
  v12 = (*v105)-- == 1;
  if ( !v12 )
    goto LABEL_244;
  (*(void (**)(void))(*((_QWORD *)v105 + 1) + 48LL))();
  v106 = v119;
  if ( !v119 )
    goto LABEL_247;
LABEL_245:
  v12 = (*v106)-- == 1;
  if ( v12 )
    (*(void (**)(void))(*((_QWORD *)v106 + 1) + 48LL))();
LABEL_247:
  v107 = v120;
  if ( v120 )
  {
    v12 = (*v120)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v107 + 1) + 48LL))();
  }
  v108 = v121;
  if ( v121 )
  {
    v12 = (*v121)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v108 + 1) + 48LL))();
  }
  v109 = v122;
  if ( v122 )
  {
    v12 = (*v122)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v109 + 1) + 48LL))();
  }
  v110 = v123;
  if ( v123 )
  {
    v12 = (*v123)-- == 1;
    if ( v12 )
      (*(void (**)(void))(*((_QWORD *)v110 + 1) + 48LL))();
  }
  v111 = v124;
  if ( v124 && (v12 = *v124 == 1, --*v124, v12) )
  {
    (*(void (**)(void))(*((_QWORD *)v111 + 1) + 48LL))();
    v112 = v125;
    if ( !v125 )
      goto LABEL_263;
  }
  else
  {
    v112 = v125;
    if ( !v125 )
      goto LABEL_263;
  }
  v12 = (*v112)-- == 1;
  if ( v12 )
  {
    (*(void (**)(void))(*((_QWORD *)v112 + 1) + 48LL))();
    if ( v20 == 1 )
      goto LABEL_264;
    goto LABEL_270;
  }
LABEL_263:
  if ( v20 == 1 )
  {
LABEL_264:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_270:
  if ( v103 )
    return v103;
  v103 = *(_DWORD **)(qword_180011940 + 224);
  if ( v103 )
  {
    ++*v103;
    return v103;
  }
  return 0;
}


// 0x180004ba0 CardMasterMergeLogic__pick_perfect_cell

void *__fastcall CardMasterMergeLogic__pick_perfect_cell(void *frame, void *args)
{
  __int64 v4; // r13
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  __int64 *v8; // r13
  __int64 (__fastcall *v9)(_QWORD, __int64, __int64, __int64, __int64, __int64); // rbp
  _DWORD *v10; // rbx
  __int64 v11; // rsi
  __int64 v12; // rdi
  bool v13; // zf
  __int64 (__fastcall *v14)(__int64, __int64); // rax
  __int64 v15; // rsi
  __int64 (__fastcall *v16)(__int64, __int64); // rax
  _DWORD *v17; // r8
  _DWORD *v18; // r9
  int v19; // r14d
  __int64 v20; // rax
  __int64 v21; // rax
  _DWORD *v22; // rcx
  __int64 (__fastcall *v23)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v24; // rsi
  __int64 v25; // rdi
  __int64 (__fastcall *v26)(__int64, __int64); // rax
  __int64 v27; // rax
  _DWORD *v28; // rax
  _DWORD *v29; // rcx
  __int64 (__fastcall *v30)(char *, __int64, _DWORD *); // rbp
  _DWORD *v31; // r9
  __int64 v32; // rax
  __int64 v33; // rsi
  int v34; // edi
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v36; // rbx
  __int64 v37; // rsi
  __int64 v38; // rdi
  _DWORD *v39; // rsi
  int v40; // edi
  __int64 (__fastcall *v41)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v42; // rbx
  __int64 v43; // rsi
  __int64 v44; // rdi
  __int64 (__fastcall *v45)(__int64, __int64); // rax
  __int64 v46; // rax
  __int64 v47; // rax
  __int64 (__fastcall *v48)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  unsigned int (__fastcall *v49)(char *, __int64, __int64, _DWORD **); // r15
  _DWORD *v50; // rbx
  __int64 v51; // rsi
  __int64 v52; // rdi
  __int64 (__fastcall *v53)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v54; // rbx
  __int64 v55; // rsi
  __int64 v56; // rdi
  __int64 (__fastcall *v57)(__int64, __int64); // rax
  __int64 v58; // rax
  __int64 v59; // rax
  _DWORD *v60; // rcx
  _DWORD *v61; // rcx
  _DWORD *v62; // rsi
  int v63; // edi
  __int64 v64; // rsi
  __int64 (__fastcall *v65)(__int64, __int64); // rax
  __int64 v66; // rax
  __int64 v67; // rax
  _DWORD *v68; // rcx
  __int64 (__fastcall *v69)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v70; // rbx
  __int64 v71; // rsi
  __int64 v72; // rdi
  __int64 (__fastcall *v73)(__int64, __int64); // rax
  _DWORD *v74; // r8
  __int64 v75; // rax
  __int64 v76; // rax
  _DWORD *v77; // rdi
  _DWORD *v78; // rcx
  int v79; // esi
  __int64 (__fastcall *v80)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v81; // rbx
  __int64 v82; // rsi
  __int64 v83; // rdi
  __int64 (__fastcall *v84)(__int64, __int64); // rax
  __int64 v85; // rax
  __int64 v86; // rax
  _DWORD *v87; // rcx
  _DWORD *v88; // rsi
  __int64 v89; // rax
  _DWORD *v90; // rdi
  __int64 v91; // rax
  _DWORD *v92; // rcx
  __int64 (__fastcall *v93)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v94; // rdi
  __int64 v95; // r12
  __int64 (__fastcall *v96)(__int64, __int64, __int64); // rsi
  _DWORD *v97; // rbp
  __int64 v98; // rdi
  __int64 v99; // rbx
  _BOOL8 v100; // r15
  __int64 v101; // rax
  __int64 v102; // rax
  _DWORD *v103; // rcx
  _DWORD *v104; // rbx
  __int64 v105; // rdi
  __int64 v106; // rsi
  __int64 (__fastcall *v107)(_DWORD *, __int64); // rax
  _DWORD *v108; // rcx
  __int64 v109; // rax
  __int64 v110; // rdi
  __int64 v111; // rbx
  _DWORD *v112; // rcx
  __int64 (__fastcall *v113)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  _DWORD *v114; // rdi
  __int64 v115; // rsi
  __int64 (__fastcall *v116)(__int64, __int64, __int64); // rdi
  __int64 (__fastcall *v117)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // r15
  __int64 v118; // rsi
  _DWORD *v119; // rax
  _DWORD *v120; // rcx
  _DWORD *v121; // rax
  __int64 (__fastcall *v122)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v123; // rsi
  __int64 v124; // r12
  __int64 (__fastcall *v125)(__int64, __int64, __int64); // rdi
  _DWORD *v126; // rbx
  __int64 v127; // rbp
  __int64 v128; // rsi
  __int64 v129; // rax
  __int64 v130; // rbx
  _DWORD *v131; // rdi
  __int64 (__fastcall *v132)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v133; // rsi
  __int64 v134; // rbp
  __int64 (__fastcall *v135)(__int64, __int64, __int64); // r15
  _DWORD *v136; // rbx
  __int64 v137; // r14
  __int64 v138; // rsi
  __int64 v139; // rax
  __int64 v140; // rax
  _DWORD *v141; // rcx
  _DWORD *v142; // rdx
  _DWORD *v143; // r12
  __int64 v144; // rax
  __int64 v145; // rax
  __int64 v146; // rax
  __int64 v147; // rax
  __int64 (__fastcall *v148)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v149; // rbx
  __int64 v150; // rdi
  __int64 v151; // rsi
  __int64 (__fastcall *v152)(__int64, __int64); // rax
  __int64 v153; // rax
  __int64 v154; // rax
  int v155; // eax
  int v156; // edi
  _DWORD *v157; // rbx
  __int64 v158; // rdi
  __int64 v159; // rsi
  _DWORD *v160; // rcx
  int v161; // r15d
  _DWORD *v162; // rcx
  _DWORD *v163; // rcx
  _DWORD *v164; // rcx
  _DWORD *v165; // rcx
  _DWORD *v166; // rcx
  _DWORD *v167; // rcx
  _DWORD *v168; // rcx
  _DWORD *v169; // rcx
  _DWORD *v170; // rcx
  _DWORD *v171; // rcx
  _DWORD *v172; // rcx
  _DWORD *v173; // rcx
  _DWORD *v174; // rcx
  _DWORD *v175; // rcx
  _DWORD *v176; // rcx
  _DWORD *v177; // rcx
  _DWORD *v178; // rcx
  _DWORD *v179; // rcx
  _DWORD *v180; // rcx
  _DWORD *v181; // rsi
  __int64 v182; // rax
  _DWORD *v183; // r12
  __int64 v184; // rax
  _DWORD *v185; // rcx
  __int64 v186; // rax
  __int64 (__fastcall *v187)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v188; // rsi
  __int64 v189; // r12
  __int64 (__fastcall *v190)(__int64, __int64, __int64); // rbp
  _DWORD *v191; // rsi
  __int64 v192; // rbx
  __int64 v193; // rdi
  __int64 v194; // rax
  __int64 v195; // rax
  _DWORD *v196; // rcx
  __int64 (__fastcall *v197)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v198; // rsi
  __int64 v199; // rdi
  __int64 v200; // rbx
  __int64 (__fastcall *v201)(__int64, __int64); // rax
  __int64 v202; // rax
  __int64 v203; // rax
  _DWORD *v204; // rbx
  _DWORD *v205; // rcx
  int v206; // eax
  __int64 (__fastcall *v207)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v208; // rsi
  __int64 v209; // rdi
  __int64 v210; // rbx
  __int64 (__fastcall *v211)(__int64, __int64); // rax
  _DWORD *v212; // rcx
  __int64 v213; // rax
  __int64 v214; // rax
  int v215; // esi
  __int64 (__fastcall *v216)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v217; // rsi
  __int64 v218; // rdi
  __int64 v219; // rbx
  __int64 (__fastcall *v220)(__int64, __int64); // rax
  __int64 v221; // rax
  __int64 v222; // rax
  _DWORD *v223; // rsi
  int v224; // edi
  __int64 (__fastcall *v225)(__int64, __int64); // rax
  __int64 v226; // rax
  __int64 v227; // rax
  _DWORD *v228; // rsi
  int v229; // edi
  __int64 (__fastcall *v230)(_DWORD *, __int64); // rax
  _DWORD *v231; // rcx
  __int64 v232; // rax
  __int64 v233; // rdi
  __int64 v234; // rbx
  _DWORD *v235; // rcx
  __int64 v236; // rsi
  __int64 v237; // rax
  _DWORD *v238; // rcx
  __int64 (__fastcall *v239)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v240; // rdi
  __int64 v241; // r15
  __int64 (__fastcall *v242)(__int64, __int64, __int64); // rsi
  _DWORD *v243; // rbp
  __int64 v244; // rdi
  __int64 v245; // rbx
  __int64 v246; // rax
  _DWORD *v247; // rax
  __int64 (__fastcall *v248)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v249; // rdi
  __int64 v250; // r15
  __int64 (__fastcall *v251)(__int64, __int64, __int64); // rsi
  _DWORD *v252; // rbp
  __int64 v253; // rdi
  __int64 v254; // rbx
  __int64 v255; // rax
  _DWORD *v256; // rax
  __int64 (__fastcall *v257)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v258; // rdi
  __int64 v259; // r15
  __int64 (__fastcall *v260)(__int64, __int64, __int64); // rsi
  _DWORD *v261; // rbp
  __int64 v262; // rdi
  __int64 v263; // rbx
  __int64 v264; // rax
  _DWORD *v265; // r12
  __int64 (__fastcall *v266)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v267; // rsi
  __int64 v268; // rdi
  __int64 (__fastcall *v269)(__int64, __int64, __int64); // rbx
  _DWORD *v270; // r14
  __int64 v271; // rsi
  __int64 v272; // rbp
  __int64 v273; // rax
  __int64 v274; // rax
  __int64 v275; // rax
  __int64 v276; // rax
  _DWORD *v277; // rcx
  _DWORD *v278; // rdi
  __int64 v279; // rsi
  __int64 (__fastcall *v280)(__int64, __int64, _DWORD *, __int64, __int64); // r12
  _DWORD *v281; // rsi
  _DWORD *v282; // rdi
  __int64 v283; // rbp
  __int64 v284; // r15
  _DWORD *v285; // rbx
  __int64 v286; // rbp
  __int64 v287; // rdi
  __int64 v288; // rax
  __int64 v289; // rax
  __int64 (__fastcall *v290)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v291; // rbx
  __int64 v292; // rsi
  __int64 v293; // rdi
  __int64 (__fastcall *v294)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v295; // rbx
  __int64 v296; // rsi
  __int64 v297; // rdi
  __int64 (__fastcall *v298)(__int64, __int64); // rax
  __int64 v299; // rax
  __int64 v300; // rax
  _DWORD *v301; // rax
  _DWORD *v302; // rcx
  _DWORD *v303; // rdi
  __int64 v304; // rsi
  __int64 (__fastcall *v305)(__int64, __int64, _DWORD *, __int64, _DWORD *); // r12
  _DWORD *v306; // r15
  char v307; // r14
  _DWORD *v308; // rbx
  _DWORD *v309; // rsi
  __int64 v310; // rbp
  __int64 v311; // rdi
  __int64 v312; // rbp
  _DWORD *v313; // rax
  __int64 v314; // rax
  __int64 v315; // rax
  __int64 v316; // rdi
  int v317; // ebx
  _DWORD *v318; // rsi
  _DWORD *v319; // rdi
  __int64 v320; // rbp
  __int64 v321; // rbx
  __int64 (__fastcall *v322)(__int64, __int64); // rax
  _DWORD *v323; // r8
  __int64 v324; // rax
  __int64 v325; // rax
  _DWORD *v326; // rdi
  _DWORD *v327; // rcx
  int v328; // esi
  __int64 (__fastcall *v329)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v330; // rbx
  __int64 v331; // rsi
  __int64 v332; // rdi
  __int64 v333; // rdi
  _DWORD *v334; // rcx
  int v335; // esi
  __int64 (__fastcall *v336)(char *, __int64, __int64, __int64); // r15
  _DWORD *v337; // rbx
  __int64 v338; // rdi
  __int64 v339; // rsi
  __int64 (__fastcall *v340)(__int64, __int64); // rax
  __int64 v341; // rax
  __int64 v342; // rax
  _DWORD *v343; // rbp
  __int64 v344; // rdi
  __int64 v345; // rbx
  __int64 v346; // rax
  __int64 v347; // rsi
  int v348; // edi
  _DWORD *v349; // rdi
  __int64 v350; // rsi
  __int64 (__fastcall *v351)(char *, __int64, __int64, __int64); // r15
  _DWORD *v352; // rbx
  __int64 v353; // rdi
  __int64 v354; // rsi
  __int64 (__fastcall *v355)(__int64, __int64, _DWORD *, __int64, _DWORD *); // r12
  _DWORD *v356; // r15
  char v357; // r14
  _DWORD *v358; // rbx
  _DWORD *v359; // rsi
  __int64 v360; // rbp
  __int64 v361; // rdi
  __int64 v362; // rbp
  _DWORD *v363; // rax
  __int64 v364; // rax
  __int64 v365; // rax
  __int64 v366; // rdi
  int v367; // esi
  _DWORD *v368; // rbx
  __int64 v369; // rsi
  __int64 v370; // r15
  _DWORD *v371; // rbp
  __int64 v372; // rdi
  __int64 v373; // rbx
  __int64 v374; // rax
  __int64 v375; // rsi
  int v376; // edi
  _DWORD *v377; // rdi
  __int64 v378; // rsi
  __int64 (__fastcall *v379)(__int64, __int64, __int64); // r12
  _DWORD *v380; // rsi
  _DWORD *v381; // rdi
  __int64 v382; // rbp
  __int64 v383; // rbx
  __int64 (__fastcall *v384)(__int64, __int64, _DWORD *, __int64, _DWORD *); // r12
  _DWORD *v385; // r15
  char v386; // r14
  _DWORD *v387; // rbx
  _DWORD *v388; // rsi
  __int64 v389; // rbp
  __int64 v390; // rdi
  __int64 v391; // rbp
  _DWORD *v392; // rax
  __int64 v393; // rax
  __int64 v394; // rax
  __int64 v395; // rdi
  int v396; // esi
  _DWORD *v397; // rbx
  __int64 v398; // rsi
  __int64 v399; // rbp
  __int64 v400; // rax
  __int64 v401; // rax
  __int64 (__fastcall *v402)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v403; // rbx
  __int64 v404; // rsi
  __int64 v405; // rdi
  __int64 (__fastcall *v406)(__int64, __int64); // rax
  __int64 v407; // rax
  __int64 v408; // rax
  __int64 (__fastcall *v409)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v410; // rbx
  __int64 v411; // rsi
  __int64 v412; // rdi
  __int64 (__fastcall *v413)(__int64, __int64); // rax
  __int64 v414; // rax
  __int64 v415; // rax
  __int64 v416; // [rsp+20h] [rbp-198h]
  __int64 (__fastcall *v417)(__int64, __int64, __int64); // [rsp+50h] [rbp-168h]
  __int64 v418; // [rsp+50h] [rbp-168h]
  __int64 v419; // [rsp+50h] [rbp-168h]
  __int64 v420; // [rsp+50h] [rbp-168h]
  __int64 v421; // [rsp+50h] [rbp-168h]
  __int64 v422; // [rsp+50h] [rbp-168h]
  __int64 (__fastcall *v423)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  _DWORD *v424; // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v425)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v426)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v427)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v428)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v429)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  __int64 (__fastcall *v430)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-160h]
  char v431[8]; // [rsp+60h] [rbp-158h] BYREF
  __int64 v432; // [rsp+68h] [rbp-150h]
  __int64 v433; // [rsp+78h] [rbp-140h]
  _DWORD *v434; // [rsp+80h] [rbp-138h] BYREF
  _DWORD *v435; // [rsp+88h] [rbp-130h]
  _DWORD *v436; // [rsp+90h] [rbp-128h]
  _DWORD *v437; // [rsp+98h] [rbp-120h]
  _DWORD *v438; // [rsp+A0h] [rbp-118h]
  _DWORD *v439; // [rsp+A8h] [rbp-110h]
  _DWORD *v440; // [rsp+B0h] [rbp-108h]
  _DWORD *v441; // [rsp+B8h] [rbp-100h]
  _DWORD *v442; // [rsp+C0h] [rbp-F8h]
  _DWORD *v443; // [rsp+C8h] [rbp-F0h]
  _DWORD *v444; // [rsp+D0h] [rbp-E8h]
  _DWORD *v445; // [rsp+D8h] [rbp-E0h]
  _DWORD *v446; // [rsp+E0h] [rbp-D8h]
  _DWORD *v447; // [rsp+E8h] [rbp-D0h]
  _DWORD *v448; // [rsp+F0h] [rbp-C8h]
  _DWORD *v449; // [rsp+F8h] [rbp-C0h]
  _DWORD *v450; // [rsp+100h] [rbp-B8h]
  _DWORD *v451; // [rsp+108h] [rbp-B0h]
  _DWORD *v452; // [rsp+110h] [rbp-A8h]
  __int64 v453; // [rsp+118h] [rbp-A0h]
  _DWORD *v454; // [rsp+120h] [rbp-98h]
  __int64 v455; // [rsp+128h] [rbp-90h]
  _DWORD *v456; // [rsp+130h] [rbp-88h]
  __int64 v457; // [rsp+138h] [rbp-80h]
  __int64 (__fastcall *v458)(__int64, __int64, __int64, _DWORD *, __int64, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *); // [rsp+140h] [rbp-78h]
  __int64 (__fastcall *v459)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // [rsp+148h] [rbp-70h]
  _DWORD *v460; // [rsp+150h] [rbp-68h]
  __int64 v461; // [rsp+158h] [rbp-60h]
  _DWORD *v462; // [rsp+160h] [rbp-58h] BYREF
  _DWORD *v463; // [rsp+168h] [rbp-50h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v431, 0, 184);
  v432 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v433 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v431, args, 5, &v434) )
    return 0;
  v8 = (__int64 *)(v4 + 24);
  v9 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180011940 + 48);
  v10 = v434;
  if ( v434 )
    ++*v434;
  v11 = *v8;
  if ( !*v8 )
  {
    v12 = 0;
    if ( !v10 )
      goto LABEL_17;
    v13 = (*v10)-- == 1;
    if ( v13 )
      goto LABEL_11;
LABEL_15:
    if ( !v11 )
      goto LABEL_17;
LABEL_16:
    v13 = (*(_DWORD *)v11)-- == 1;
    if ( !v13 )
      goto LABEL_17;
LABEL_33:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
    goto LABEL_17;
  }
  ++*(_DWORD *)v11;
  if ( !v10 )
  {
    v12 = 0;
    v13 = (*(_DWORD *)v11)-- == 1;
    if ( !v13 )
      goto LABEL_17;
    goto LABEL_33;
  }
  v12 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v10, v11);
  v13 = (*v10)-- == 1;
  if ( !v13 )
    goto LABEL_15;
LABEL_11:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v10 + 1) + 48LL))(v10);
  if ( v11 )
    goto LABEL_16;
LABEL_17:
  v14 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v435 )
    ++*v435;
  if ( v436 )
    ++*v436;
  v15 = v14(1, 2);
  v16 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v17 = (_DWORD *)v8[1];
  if ( v17 )
    ++*v17;
  v18 = (_DWORD *)v8[2];
  if ( v18 )
    ++*v18;
  v19 = 1;
  v20 = v16(3, 1);
  v416 = v15;
  v6 = 0;
  v21 = v9(0, v12, 1, 1, v416, v20);
  if ( !v21 )
    goto LABEL_356;
  v22 = v439;
  v439 = (_DWORD *)v21;
  if ( v22 )
  {
    v13 = (*v22)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v22 + 1) + 48LL))();
  }
  v23 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v24 = v8[3];
  if ( v24 )
  {
    ++*(_DWORD *)v24;
    v25 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v24, 1);
    v13 = (*(_DWORD *)v24)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
  }
  else
  {
    v25 = 0;
  }
  v26 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v439 )
    ++*v439;
  v19 = 1;
  v27 = v26(1, 1);
  v6 = 0;
  v28 = (_DWORD *)v23(0, v25, 1, 0, v27, 0);
  if ( !v28 )
    goto LABEL_356;
  v29 = v440;
  v440 = v28;
  if ( v29 )
  {
    v13 = (*v29)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v29 + 1) + 48LL))();
    v28 = v440;
    v30 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180011940 + 64);
    if ( !v440 )
    {
      v28 = 0;
      v31 = (_DWORD *)v8[4];
      if ( !v31 )
        goto LABEL_47;
      goto LABEL_46;
    }
  }
  else
  {
    v30 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180011940 + 64);
  }
  ++*v28;
  v31 = (_DWORD *)v8[4];
  if ( v31 )
LABEL_46:
    ++*v31;
LABEL_47:
  v32 = v30(v431, 2, v28);
  if ( !v32 )
    goto LABEL_355;
  v33 = v32;
  v34 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v32);
  v13 = (*(_DWORD *)v33)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v33 + 8) + 48LL))(v33);
  if ( v34 == -1 )
    goto LABEL_355;
  if ( !v34 )
  {
    v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v36 = v438;
    if ( v438 )
      ++*v438;
    v37 = v8[13];
    if ( v37 )
    {
      ++*(_DWORD *)v37;
      if ( !v36 )
      {
        v38 = 0;
LABEL_76:
        v13 = (*(_DWORD *)v37)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
LABEL_78:
        v45 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        if ( v436 )
          ++*v436;
        v19 = 1;
        v46 = v45(1, 1);
        v6 = 0;
        v47 = v35(0, v38, 1, 0, v46, 0);
        if ( !v47 )
          goto LABEL_356;
        v13 = (*(_DWORD *)v47)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
        v48 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v49 = *(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(qword_180011940 + 152);
        v50 = v434;
        if ( v434 )
          ++*v434;
        v51 = v8[21];
        if ( v51 )
        {
          ++*(_DWORD *)v51;
          if ( !v50 )
          {
            v52 = 0;
LABEL_102:
            v13 = (*(_DWORD *)v51)-- == 1;
            if ( v13 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v51 + 8) + 48LL))(v51);
LABEL_104:
            v57 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            if ( v435 )
              ++*v435;
            if ( v436 )
              ++*v436;
            if ( v439 )
              ++*v439;
            v19 = 1;
            v58 = v57(1, 3);
            v6 = 0;
            v59 = v48(0, v52, 1, 0, v58, 0);
            if ( v49(v431, v59, 2, &v462) == -1 )
              goto LABEL_356;
            if ( !v462 )
              goto LABEL_355;
            v60 = v448;
            v448 = v462;
            if ( v60 )
            {
              v13 = (*v60)-- == 1;
              if ( v13 )
                (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
            }
            if ( !v463 )
              goto LABEL_355;
            v61 = v449;
            v449 = v463;
            if ( v61 )
            {
              v13 = (*v61)-- == 1;
              if ( v13 )
                (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
            }
            v62 = v448;
            if ( !v448 )
              goto LABEL_355;
            ++*v448;
            v63 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v62);
            v13 = (*v62)-- == 1;
            if ( v13 )
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v62 + 1) + 48LL))(v62);
            if ( v63 < 0 )
              goto LABEL_355;
            if ( v63 )
            {
              v64 = *(_QWORD *)(qword_180011940 + 240);
              if ( !v64 )
                goto LABEL_355;
            }
            else
            {
              v64 = *(_QWORD *)(qword_180011940 + 232);
              if ( !v64 )
                goto LABEL_355;
            }
            ++*(_DWORD *)v64;
            v155 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v64);
            if ( v155 >= 0 )
            {
              if ( v155 )
                goto LABEL_339;
              v13 = (*(_DWORD *)v64)-- == 1;
              if ( v13 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v64 + 8) + 48LL))(v64);
              v223 = v449;
              if ( !v449 )
                goto LABEL_355;
              ++*v449;
              v224 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v223);
              v13 = (*v223)-- == 1;
              if ( v13 )
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v223 + 1) + 48LL))(v223);
              if ( v224 < 0 )
                goto LABEL_355;
              if ( v224 )
              {
                v64 = *(_QWORD *)(qword_180011940 + 240);
                if ( !v64 )
                  goto LABEL_355;
                goto LABEL_577;
              }
              v64 = *(_QWORD *)(qword_180011940 + 232);
              if ( v64 )
              {
LABEL_577:
                ++*(_DWORD *)v64;
                if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v64) < 0 )
                  goto LABEL_355;
LABEL_339:
                v156 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v64);
                v13 = (*(_DWORD *)v64)-- == 1;
                if ( v13 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v64 + 8) + 48LL))(v64);
                if ( v156 == -1 )
                  goto LABEL_355;
                if ( !v156 )
                {
                  v157 = v448;
                  if ( v448 )
                    ++*v448;
                  v158 = v8[11];
                  if ( v158 )
                  {
                    ++*(_DWORD *)v158;
                    if ( !v157 )
                    {
                      v159 = 0;
LABEL_580:
                      v13 = (*(_DWORD *)v158)-- == 1;
                      if ( v13 )
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v158 + 8) + 48LL))(v158);
LABEL_582:
                      v230 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
                      v231 = (_DWORD *)v8[12];
                      if ( v231 )
                        ++*v231;
                      v232 = v230(v231, 30);
                      v233 = v232;
                      if ( v159 && v232 )
                      {
                        v234 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v159, v232);
                        v13 = (*(_DWORD *)v159)-- == 1;
                        if ( v13 )
LABEL_590:
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v159 + 8) + 48LL))(v159);
                      }
                      else
                      {
                        v234 = 0;
                        if ( v159 )
                        {
                          v13 = (*(_DWORD *)v159)-- == 1;
                          if ( v13 )
                            goto LABEL_590;
                        }
                      }
                      if ( v233 )
                      {
                        v13 = (*(_DWORD *)v233)-- == 1;
                        if ( v13 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v233 + 8) + 48LL))(v233);
                      }
                      if ( !v234 )
                        goto LABEL_355;
                      v235 = v450;
                      v450 = (_DWORD *)v234;
                      if ( v235 )
                      {
                        v13 = (*v235)-- == 1;
                        if ( v13 )
                          (*(void (**)(void))(*((_QWORD *)v235 + 1) + 48LL))();
                      }
                      v425 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_180011940 + 48);
                      v236 = v8[22];
                      if ( v236 )
                      {
                        ++*(_DWORD *)v236;
                        v418 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                 v431,
                                 v236,
                                 1);
                        v13 = (*(_DWORD *)v236)-- == 1;
                        if ( v13 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v236 + 8) + 48LL))(v236);
                      }
                      else
                      {
                        v418 = 0;
                      }
                      v237 = qword_180011940;
                      v459 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_180011940 + 40);
                      v238 = (_DWORD *)v8[23];
                      if ( v238 )
                      {
                        ++*v238;
                        v237 = qword_180011940;
                      }
                      v458 = (__int64 (__fastcall *)(__int64, __int64, __int64, _DWORD *, __int64, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *))v238;
                      v239 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v237 + 48);
                      v240 = v8[9];
                      if ( v240 )
                      {
                        ++*(_DWORD *)v240;
                        v241 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                 v431,
                                 v240,
                                 1);
                        v13 = (*(_DWORD *)v240)-- == 1;
                        if ( v13 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v240 + 8) + 48LL))(v240);
                      }
                      else
                      {
                        v241 = 0;
                      }
                      v242 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                      v243 = v448;
                      if ( v448 )
                        ++*v448;
                      v244 = v8[10];
                      if ( v244 )
                      {
                        ++*(_DWORD *)v244;
                        if ( !v243 )
                        {
                          v245 = 0;
LABEL_622:
                          v13 = (*(_DWORD *)v244)-- == 1;
                          if ( v13 )
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v244 + 8) + 48LL))(v244);
LABEL_624:
                          v246 = v242(1, 1, v245);
                          v457 = v239(0, v241, 1, 0, v246, 0);
                          v247 = (_DWORD *)v8[24];
                          if ( v247 )
                            ++*v247;
                          v456 = v247;
                          v248 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                          v249 = v8[9];
                          if ( v249 )
                          {
                            ++*(_DWORD *)v249;
                            v250 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                     v431,
                                     v249,
                                     1);
                            v13 = (*(_DWORD *)v249)-- == 1;
                            if ( v13 )
                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v249 + 8) + 48LL))(v249);
                          }
                          else
                          {
                            v250 = 0;
                          }
                          v251 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                          v252 = v449;
                          if ( v449 )
                            ++*v449;
                          v253 = v8[10];
                          if ( v253 )
                          {
                            ++*(_DWORD *)v253;
                            if ( !v252 )
                            {
                              v254 = 0;
LABEL_642:
                              v13 = (*(_DWORD *)v253)-- == 1;
                              if ( v13 )
                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v253 + 8) + 48LL))(v253);
LABEL_644:
                              v255 = v251(1, 1, v254);
                              v455 = v248(0, v250, 1, 0, v255, 0);
                              v256 = (_DWORD *)v8[16];
                              if ( v256 )
                                ++*v256;
                              v454 = v256;
                              v257 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                              v258 = v8[9];
                              if ( v258 )
                              {
                                ++*(_DWORD *)v258;
                                v259 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                         v431,
                                         v258,
                                         1);
                                v13 = (*(_DWORD *)v258)-- == 1;
                                if ( v13 )
                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v258 + 8) + 48LL))(v258);
                              }
                              else
                              {
                                v259 = 0;
                              }
                              v260 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                              v261 = v450;
                              if ( v450 )
                                ++*v450;
                              v262 = v8[16];
                              if ( v262 )
                              {
                                ++*(_DWORD *)v262;
                                if ( !v261 )
                                {
                                  v263 = 0;
LABEL_662:
                                  v13 = (*(_DWORD *)v262)-- == 1;
                                  if ( v13 )
                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v262 + 8) + 48LL))(v262);
LABEL_664:
                                  v264 = v260(1, 1, v263);
                                  v453 = v257(0, v259, 1, 0, v264, 0);
                                  v265 = (_DWORD *)v8[17];
                                  if ( v265 )
                                    ++*v265;
                                  v266 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v267 = v8[9];
                                  if ( v267 )
                                  {
                                    ++*(_DWORD *)v267;
                                    v268 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v431,
                                             v267,
                                             1);
                                    v13 = (*(_DWORD *)v267)-- == 1;
                                    if ( v13 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v267 + 8) + 48LL))(v267);
                                  }
                                  else
                                  {
                                    v268 = 0;
                                  }
                                  v269 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                                  v270 = v450;
                                  if ( v450 )
                                    ++*v450;
                                  v271 = v8[17];
                                  if ( v271 )
                                  {
                                    ++*(_DWORD *)v271;
                                    if ( !v270 )
                                    {
                                      v272 = 0;
LABEL_682:
                                      v13 = (*(_DWORD *)v271)-- == 1;
                                      if ( v13 )
                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v271 + 8) + 48LL))(v271);
LABEL_684:
                                      v19 = 1;
                                      v273 = v269(1, 1, v272);
                                      v6 = 0;
                                      v274 = v266(0, v268, 1, 0, v273, 0);
                                      v275 = ((__int64 (__fastcall *)(__int64, __int64, _QWORD, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64))v459)(
                                               3,
                                               4,
                                               v458,
                                               v457,
                                               v456,
                                               v455,
                                               v454,
                                               v453,
                                               v265,
                                               v274);
                                      v276 = v425(0, v418, 0, 1, 0, v275);
                                      if ( !v276 )
                                        goto LABEL_356;
                                      v277 = v451;
                                      v451 = (_DWORD *)v276;
                                      if ( v277 )
                                      {
                                        v13 = (*v277)-- == 1;
                                        if ( v13 )
                                          (*(void (**)(void))(*((_QWORD *)v277 + 1) + 48LL))();
                                      }
                                      v426 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                      v278 = v434;
                                      if ( v434 )
                                        ++*v434;
                                      v279 = v8[25];
                                      if ( v279 )
                                      {
                                        ++*(_DWORD *)v279;
                                        if ( !v278 )
                                        {
                                          v419 = 0;
LABEL_700:
                                          v13 = (*(_DWORD *)v279)-- == 1;
                                          if ( v13 )
                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v279 + 8) + 48LL))(v279);
LABEL_702:
                                          v280 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, __int64))(qword_180011940 + 40);
                                          v281 = v435;
                                          if ( v435 )
                                            ++*v435;
                                          v282 = v451;
                                          if ( v451 )
                                            ++*v451;
                                          v283 = v8[23];
                                          if ( v283 )
                                          {
                                            ++*(_DWORD *)v283;
                                            if ( !v282 )
                                            {
                                              v284 = 0;
LABEL_716:
                                              v13 = (*(_DWORD *)v283)-- == 1;
                                              if ( v13 )
                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v283 + 8) + 48LL))(v283);
LABEL_718:
                                              v285 = v451;
                                              if ( v451 )
                                                ++*v451;
                                              v286 = v8[24];
                                              if ( v286 )
                                              {
                                                ++*(_DWORD *)v286;
                                                if ( !v285 )
                                                {
                                                  v287 = 0;
LABEL_730:
                                                  v13 = (*(_DWORD *)v286)-- == 1;
                                                  if ( v13 )
                                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v286 + 8) + 48LL))(v286);
LABEL_732:
                                                  v19 = 1;
                                                  v288 = v280(1, 3, v281, v284, v287);
                                                  v6 = 0;
                                                  v289 = v426(0, v419, 1, 0, v288, 0);
                                                  if ( !v289 )
                                                    goto LABEL_356;
                                                  v13 = (*(_DWORD *)v289)-- == 1;
                                                  if ( v13 )
                                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v289 + 8) + 48LL))(v289);
                                                  v290 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                  v291 = v437;
                                                  if ( v437 )
                                                    ++*v437;
                                                  v292 = v8[13];
                                                  if ( v292 )
                                                  {
                                                    ++*(_DWORD *)v292;
                                                    if ( !v291 )
                                                    {
                                                      v293 = 0;
LABEL_756:
                                                      v13 = (*(_DWORD *)v292)-- == 1;
                                                      if ( v13 )
                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v292 + 8) + 48LL))(v292);
LABEL_758:
                                                      v298 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                                      if ( v451 )
                                                        ++*v451;
                                                      v19 = 1;
                                                      v299 = v298(1, 1);
                                                      v6 = 0;
                                                      v300 = v290(0, v293, 1, 0, v299, 0);
                                                      if ( !v300 )
                                                        goto LABEL_356;
                                                      v13 = (*(_DWORD *)v300)-- == 1;
                                                      if ( v13 )
                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v300 + 8) + 48LL))(v300);
                                                      v301 = (_DWORD *)v8[26];
                                                      if ( !v301 )
                                                        goto LABEL_355;
                                                      ++*v301;
                                                      v302 = v452;
                                                      v452 = v301;
                                                      if ( v302 )
                                                      {
                                                        v13 = (*v302)-- == 1;
                                                        if ( v13 )
                                                          (*(void (**)(void))(*((_QWORD *)v302 + 1) + 48LL))();
                                                      }
                                                      v427 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                      v303 = v434;
                                                      if ( v434 )
                                                        ++*v434;
                                                      v304 = *v8;
                                                      if ( *v8 )
                                                      {
                                                        ++*(_DWORD *)v304;
                                                        if ( !v303 )
                                                        {
                                                          v420 = 0;
LABEL_783:
                                                          v13 = (*(_DWORD *)v304)-- == 1;
                                                          if ( v13 )
                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v304 + 8)
                                                                                            + 48LL))(v304);
LABEL_785:
                                                          v305 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, _DWORD *))(qword_180011940 + 40);
                                                          v306 = v435;
                                                          v307 = 1;
                                                          if ( v435 && (++*v435, (v308 = v435) != 0) )
                                                          {
                                                            ++*v435;
                                                            v307 = 0;
                                                            v309 = v451;
                                                            if ( !v451 )
                                                            {
LABEL_791:
                                                              v310 = v8[24];
                                                              if ( v310 )
                                                              {
                                                                ++*(_DWORD *)v310;
                                                                if ( !v309 )
                                                                {
                                                                  v311 = 0;
LABEL_801:
                                                                  v13 = (*(_DWORD *)v310)-- == 1;
                                                                  if ( v13 )
                                                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v310 + 8) + 48LL))(v310);
LABEL_803:
                                                                  if ( v308 && v311 )
                                                                  {
                                                                    v312 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                                                             v308,
                                                                             v311);
                                                                    v13 = (*v308)-- == 1;
                                                                    if ( v13 )
LABEL_809:
                                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v308 + 1) + 48LL))(v308);
LABEL_810:
                                                                    if ( v311 )
                                                                    {
                                                                      v13 = (*(_DWORD *)v311)-- == 1;
                                                                      if ( v13 )
                                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v311 + 8) + 48LL))(v311);
                                                                    }
                                                                    v313 = (_DWORD *)v8[2];
                                                                    if ( v313 )
                                                                      ++*v313;
                                                                    v19 = 1;
                                                                    v314 = v305(1, 3, v306, v312, v313);
                                                                    v6 = 0;
                                                                    v315 = v427(0, v420, 1, 0, v314, 0);
                                                                    if ( !v315 )
                                                                      goto LABEL_356;
                                                                    v316 = v315;
                                                                    v317 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v315);
                                                                    v13 = (*(_DWORD *)v316)-- == 1;
                                                                    if ( v13 )
                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v316 + 8) + 48LL))(v316);
                                                                    if ( v317 == -1 )
                                                                      goto LABEL_355;
                                                                    v318 = v435;
                                                                    if ( v435 )
                                                                      ++*v435;
                                                                    v319 = v451;
                                                                    if ( v451 )
                                                                      ++*v451;
                                                                    if ( v317 )
                                                                    {
                                                                      v320 = v8[24];
                                                                      if ( v320 )
                                                                      {
                                                                        ++*(_DWORD *)v320;
                                                                        if ( v319 )
                                                                          goto LABEL_826;
                                                                        goto LABEL_852;
                                                                      }
                                                                    }
                                                                    else
                                                                    {
                                                                      v320 = v8[23];
                                                                      if ( v320 )
                                                                      {
                                                                        ++*(_DWORD *)v320;
                                                                        if ( v319 )
                                                                        {
LABEL_826:
                                                                          v321 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                   v319,
                                                                                   v320);
                                                                          v13 = (*v319)-- == 1;
                                                                          if ( v13 )
                                                                            goto LABEL_827;
                                                                          goto LABEL_856;
                                                                        }
LABEL_852:
                                                                        v321 = 0;
                                                                        v13 = (*(_DWORD *)v320)-- == 1;
                                                                        if ( v13 )
                                                                          goto LABEL_858;
                                                                        goto LABEL_859;
                                                                      }
                                                                    }
                                                                    v321 = 0;
                                                                    if ( !v319 )
                                                                      goto LABEL_863;
                                                                    v13 = (*v319)-- == 1;
                                                                    if ( v13 )
                                                                    {
LABEL_827:
                                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v319 + 1) + 48LL))(v319);
                                                                      if ( !v320 )
                                                                        goto LABEL_859;
LABEL_857:
                                                                      v13 = (*(_DWORD *)v320)-- == 1;
                                                                      if ( v13 )
LABEL_858:
                                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v320 + 8) + 48LL))(v320);
LABEL_859:
                                                                      if ( v318 && v321 )
                                                                      {
                                                                        v333 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                                                                 v318,
                                                                                 v321);
                                                                        v13 = (*v318)-- == 1;
                                                                        if ( v13 )
LABEL_865:
                                                                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v318 + 1) + 48LL))(v318);
LABEL_866:
                                                                        if ( v321 )
                                                                        {
                                                                          v13 = (*(_DWORD *)v321)-- == 1;
                                                                          if ( v13 )
                                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v321 + 8) + 48LL))(v321);
                                                                        }
                                                                        if ( !v333 )
                                                                          goto LABEL_355;
                                                                        v334 = v452;
                                                                        v452 = (_DWORD *)v333;
                                                                        if ( v334 )
                                                                        {
                                                                          v13 = (*v334)-- == 1;
                                                                          if ( v13 )
                                                                            (*(void (**)(void))(*((_QWORD *)v334 + 1)
                                                                                              + 48LL))();
                                                                          v333 = (__int64)v452;
                                                                          if ( !v452 )
                                                                            goto LABEL_355;
                                                                        }
                                                                        ++*(_DWORD *)v333;
                                                                        v335 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v333);
                                                                        v13 = (*(_DWORD *)v333)-- == 1;
                                                                        if ( v13 )
                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v333 + 8) + 48LL))(v333);
                                                                        if ( v335 == -1 )
                                                                          goto LABEL_355;
                                                                        if ( !v335 )
                                                                          goto LABEL_878;
                                                                        v336 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_180011940 + 64);
                                                                        v337 = v452;
                                                                        if ( v452 )
                                                                          ++*v452;
                                                                        v338 = v8[10];
                                                                        if ( v338 )
                                                                        {
                                                                          ++*(_DWORD *)v338;
                                                                          if ( !v337 )
                                                                          {
                                                                            v339 = 0;
LABEL_910:
                                                                            v13 = (*(_DWORD *)v338)-- == 1;
                                                                            if ( v13 )
                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v338 + 8) + 48LL))(v338);
LABEL_912:
                                                                            v343 = v451;
                                                                            if ( v451 )
                                                                              ++*v451;
                                                                            v344 = v8[23];
                                                                            if ( v344 )
                                                                            {
                                                                              ++*(_DWORD *)v344;
                                                                              if ( !v343 )
                                                                              {
                                                                                v345 = 0;
LABEL_924:
                                                                                v13 = (*(_DWORD *)v344)-- == 1;
                                                                                if ( v13 )
                                                                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v344 + 8) + 48LL))(v344);
LABEL_926:
                                                                                v346 = v336(v431, 2, v339, v345);
                                                                                if ( !v346 )
                                                                                  goto LABEL_355;
                                                                                v347 = v346;
                                                                                v348 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v346);
                                                                                v13 = (*(_DWORD *)v347)-- == 1;
                                                                                if ( v13 )
                                                                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v347 + 8) + 48LL))(v347);
                                                                                if ( v348 == -1 )
                                                                                  goto LABEL_355;
                                                                                if ( v348 )
                                                                                {
                                                                                  v428 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                  v349 = v434;
                                                                                  if ( v434 )
                                                                                    ++*v434;
                                                                                  v350 = *v8;
                                                                                  if ( *v8 )
                                                                                  {
                                                                                    ++*(_DWORD *)v350;
                                                                                    if ( !v349 )
                                                                                    {
                                                                                      v421 = 0;
LABEL_950:
                                                                                      v13 = (*(_DWORD *)v350)-- == 1;
                                                                                      if ( v13 )
                                                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v350 + 8) + 48LL))(v350);
LABEL_952:
                                                                                      v355 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, _DWORD *))(qword_180011940 + 40);
                                                                                      v356 = v435;
                                                                                      v357 = 1;
                                                                                      if ( v435
                                                                                        && (++*v435, (v358 = v435) != 0) )
                                                                                      {
                                                                                        ++*v435;
                                                                                        v357 = 0;
                                                                                        v359 = v451;
                                                                                        if ( !v451 )
                                                                                        {
LABEL_958:
                                                                                          v360 = v8[24];
                                                                                          if ( v360 )
                                                                                          {
                                                                                            ++*(_DWORD *)v360;
                                                                                            if ( !v359 )
                                                                                            {
                                                                                              v361 = 0;
LABEL_968:
                                                                                              v13 = (*(_DWORD *)v360)-- == 1;
                                                                                              if ( v13 )
                                                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v360 + 8) + 48LL))(v360);
LABEL_970:
                                                                                              if ( v358 && v361 )
                                                                                              {
                                                                                                v362 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v358, v361);
                                                                                                v13 = (*v358)-- == 1;
                                                                                                if ( v13 )
LABEL_976:
                                                                                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v358 + 1) + 48LL))(v358);
LABEL_977:
                                                                                                if ( v361 )
                                                                                                {
                                                                                                  v13 = (*(_DWORD *)v361)-- == 1;
                                                                                                  if ( v13 )
                                                                                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v361 + 8) + 48LL))(v361);
                                                                                                }
                                                                                                v363 = (_DWORD *)v8[2];
                                                                                                if ( v363 )
                                                                                                  ++*v363;
                                                                                                v19 = 1;
                                                                                                v364 = v355(1, 3, v356, v362, v363);
                                                                                                v6 = 0;
                                                                                                v365 = v428(0, v421, 1, 0, v364, 0);
                                                                                                if ( !v365 )
                                                                                                  goto LABEL_356;
                                                                                                v366 = v365;
                                                                                                v367 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v365);
                                                                                                v13 = (*(_DWORD *)v366)-- == 1;
                                                                                                if ( v13 )
                                                                                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v366 + 8) + 48LL))(v366);
                                                                                                if ( v367 == -1 )
                                                                                                  goto LABEL_355;
                                                                                                if ( v367 )
                                                                                                {
                                                                                                  v429 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                                  v368 = v438;
                                                                                                  if ( v438 )
                                                                                                    ++*v438;
                                                                                                  v369 = v8[13];
                                                                                                  if ( v369 )
                                                                                                  {
                                                                                                    ++*(_DWORD *)v369;
                                                                                                    if ( !v368 )
                                                                                                    {
                                                                                                      v370 = 0;
LABEL_1032:
                                                                                                      v13 = (*(_DWORD *)v369)-- == 1;
                                                                                                      if ( v13 )
                                                                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v369 + 8) + 48LL))(v369);
LABEL_1034:
                                                                                                      v379 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                                                                                                      v380 = v435;
                                                                                                      if ( v435 )
                                                                                                        ++*v435;
                                                                                                      v381 = v451;
                                                                                                      if ( v451 )
                                                                                                        ++*v451;
                                                                                                      v382 = v8[24];
                                                                                                      if ( v382 )
                                                                                                      {
                                                                                                        ++*(_DWORD *)v382;
                                                                                                        if ( v381 )
                                                                                                          goto LABEL_1040;
                                                                                                        goto LABEL_1105;
                                                                                                      }
                                                                                                      goto LABEL_1107;
                                                                                                    }
                                                                                                    v370 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v368, v369);
                                                                                                    v13 = (*v368)-- == 1;
                                                                                                    if ( v13 )
                                                                                                    {
LABEL_992:
                                                                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v368 + 1) + 48LL))(v368);
                                                                                                      if ( !v369 )
                                                                                                        goto LABEL_1034;
                                                                                                      goto LABEL_1032;
                                                                                                    }
                                                                                                  }
                                                                                                  else
                                                                                                  {
                                                                                                    v370 = 0;
                                                                                                    if ( !v368 )
                                                                                                      goto LABEL_1034;
                                                                                                    v13 = (*v368)-- == 1;
                                                                                                    if ( v13 )
                                                                                                      goto LABEL_992;
                                                                                                  }
                                                                                                  if ( !v369 )
                                                                                                    goto LABEL_1034;
                                                                                                  goto LABEL_1032;
                                                                                                }
LABEL_1125:
                                                                                                v402 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                                v403 = v438;
                                                                                                if ( v438 )
                                                                                                  ++*v438;
                                                                                                v404 = v8[13];
                                                                                                if ( v404 )
                                                                                                {
                                                                                                  ++*(_DWORD *)v404;
                                                                                                  if ( !v403 )
                                                                                                  {
                                                                                                    v405 = 0;
LABEL_1137:
                                                                                                    v13 = (*(_DWORD *)v404)-- == 1;
                                                                                                    if ( v13 )
                                                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v404 + 8) + 48LL))(v404);
LABEL_1139:
                                                                                                    v406 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                                                                                    if ( v452 )
                                                                                                      ++*v452;
                                                                                                    v19 = 1;
                                                                                                    v407 = v406(1, 1);
                                                                                                    v6 = 0;
                                                                                                    v408 = v402(0, v405, 1, 0, v407, 0);
                                                                                                    if ( !v408 )
                                                                                                      goto LABEL_356;
                                                                                                    v13 = (*(_DWORD *)v408)-- == 1;
                                                                                                    if ( v13 )
                                                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v408 + 8) + 48LL))(v408);
                                                                                                    v409 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                                    v410 = v434;
                                                                                                    if ( v434 )
                                                                                                      ++*v434;
                                                                                                    v411 = v8[6];
                                                                                                    if ( v411 )
                                                                                                    {
                                                                                                      ++*(_DWORD *)v411;
                                                                                                      if ( !v410 )
                                                                                                      {
                                                                                                        v412 = 0;
LABEL_1156:
                                                                                                        v13 = (*(_DWORD *)v411)-- == 1;
                                                                                                        if ( v13 )
                                                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v411 + 8) + 48LL))(v411);
LABEL_1158:
                                                                                                        v413 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                                                                                        if ( v435 )
                                                                                                          ++*v435;
                                                                                                        if ( v452 )
                                                                                                          ++*v452;
                                                                                                        if ( v437 )
                                                                                                          ++*v437;
                                                                                                        if ( v438 )
                                                                                                          ++*v438;
                                                                                                        v19 = 1;
                                                                                                        v414 = v413(1, 4);
                                                                                                        v6 = 0;
                                                                                                        v415 = v409(0, v412, 1, 0, v414, 0);
                                                                                                        if ( v415 )
                                                                                                        {
                                                                                                          v13 = (*(_DWORD *)v415)-- == 1;
                                                                                                          if ( v13 )
                                                                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v415 + 8) + 48LL))(v415);
LABEL_878:
                                                                                                          v19 = 0;
                                                                                                          goto LABEL_355;
                                                                                                        }
LABEL_356:
                                                                                                        v162 = v434;
                                                                                                        if ( !v434 )
                                                                                                          goto LABEL_359;
                                                                                                        goto LABEL_357;
                                                                                                      }
                                                                                                      v412 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v410, v411);
                                                                                                      v13 = (*v410)-- == 1;
                                                                                                      if ( v13 )
                                                                                                      {
LABEL_1149:
                                                                                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v410 + 1) + 48LL))(v410);
                                                                                                        if ( !v411 )
                                                                                                          goto LABEL_1158;
                                                                                                        goto LABEL_1156;
                                                                                                      }
                                                                                                    }
                                                                                                    else
                                                                                                    {
                                                                                                      v412 = 0;
                                                                                                      if ( !v410 )
                                                                                                        goto LABEL_1158;
                                                                                                      v13 = (*v410)-- == 1;
                                                                                                      if ( v13 )
                                                                                                        goto LABEL_1149;
                                                                                                    }
                                                                                                    if ( !v411 )
                                                                                                      goto LABEL_1158;
                                                                                                    goto LABEL_1156;
                                                                                                  }
                                                                                                  v405 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v403, v404);
                                                                                                  v13 = (*v403)-- == 1;
                                                                                                  if ( v13 )
                                                                                                  {
LABEL_1130:
                                                                                                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v403 + 1) + 48LL))(v403);
                                                                                                    if ( !v404 )
                                                                                                      goto LABEL_1139;
                                                                                                    goto LABEL_1137;
                                                                                                  }
                                                                                                }
                                                                                                else
                                                                                                {
                                                                                                  v405 = 0;
                                                                                                  if ( !v403 )
                                                                                                    goto LABEL_1139;
                                                                                                  v13 = (*v403)-- == 1;
                                                                                                  if ( v13 )
                                                                                                    goto LABEL_1130;
                                                                                                }
                                                                                                if ( !v404 )
                                                                                                  goto LABEL_1139;
                                                                                                goto LABEL_1137;
                                                                                              }
LABEL_974:
                                                                                              v362 = 0;
                                                                                              if ( !v357 )
                                                                                              {
                                                                                                v13 = (*v358)-- == 1;
                                                                                                if ( v13 )
                                                                                                  goto LABEL_976;
                                                                                              }
                                                                                              goto LABEL_977;
                                                                                            }
                                                                                            v361 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                                     v359,
                                                                                                     v360);
                                                                                            v13 = (*v359)-- == 1;
                                                                                            if ( v13 )
                                                                                              goto LABEL_961;
                                                                                          }
                                                                                          else
                                                                                          {
                                                                                            v361 = 0;
                                                                                            if ( !v359 )
                                                                                              goto LABEL_974;
                                                                                            v13 = (*v359)-- == 1;
                                                                                            if ( v13 )
                                                                                            {
LABEL_961:
                                                                                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v359 + 1) + 48LL))(v359);
                                                                                              if ( !v360 )
                                                                                                goto LABEL_970;
                                                                                              goto LABEL_968;
                                                                                            }
                                                                                          }
                                                                                          if ( !v360 )
                                                                                            goto LABEL_970;
                                                                                          goto LABEL_968;
                                                                                        }
                                                                                      }
                                                                                      else
                                                                                      {
                                                                                        v358 = 0;
                                                                                        v359 = v451;
                                                                                        if ( !v451 )
                                                                                          goto LABEL_958;
                                                                                      }
                                                                                      ++*v359;
                                                                                      goto LABEL_958;
                                                                                    }
                                                                                    v421 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                             v349,
                                                                                             v350);
                                                                                    v13 = (*v349)-- == 1;
                                                                                    if ( v13 )
                                                                                    {
LABEL_936:
                                                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v349 + 1) + 48LL))(v349);
                                                                                      if ( !v350 )
                                                                                        goto LABEL_952;
                                                                                      goto LABEL_950;
                                                                                    }
                                                                                  }
                                                                                  else
                                                                                  {
                                                                                    v421 = 0;
                                                                                    if ( !v349 )
                                                                                      goto LABEL_952;
                                                                                    v13 = (*v349)-- == 1;
                                                                                    if ( v13 )
                                                                                      goto LABEL_936;
                                                                                  }
                                                                                  if ( !v350 )
                                                                                    goto LABEL_952;
                                                                                  goto LABEL_950;
                                                                                }
                                                                                v351 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_180011940 + 64);
                                                                                v352 = v452;
                                                                                if ( v452 )
                                                                                  ++*v452;
                                                                                v353 = v8[10];
                                                                                if ( v353 )
                                                                                {
                                                                                  ++*(_DWORD *)v353;
                                                                                  if ( !v352 )
                                                                                  {
                                                                                    v354 = 0;
LABEL_999:
                                                                                    v13 = (*(_DWORD *)v353)-- == 1;
                                                                                    if ( v13 )
                                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v353 + 8) + 48LL))(v353);
LABEL_1001:
                                                                                    v371 = v451;
                                                                                    if ( v451 )
                                                                                      ++*v451;
                                                                                    v372 = v8[24];
                                                                                    if ( v372 )
                                                                                    {
                                                                                      ++*(_DWORD *)v372;
                                                                                      if ( !v371 )
                                                                                      {
                                                                                        v373 = 0;
LABEL_1013:
                                                                                        v13 = (*(_DWORD *)v372)-- == 1;
                                                                                        if ( v13 )
                                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v372 + 8) + 48LL))(v372);
LABEL_1015:
                                                                                        v374 = v351(v431, 2, v354, v373);
                                                                                        if ( !v374 )
                                                                                          goto LABEL_355;
                                                                                        v375 = v374;
                                                                                        v376 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v374);
                                                                                        v13 = (*(_DWORD *)v375)-- == 1;
                                                                                        if ( v13 )
                                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v375 + 8) + 48LL))(v375);
                                                                                        if ( v376 == -1 )
                                                                                          goto LABEL_355;
                                                                                        if ( !v376 )
                                                                                          goto LABEL_1125;
                                                                                        v430 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                        v377 = v434;
                                                                                        if ( v434 )
                                                                                          ++*v434;
                                                                                        v378 = *v8;
                                                                                        if ( *v8 )
                                                                                        {
                                                                                          ++*(_DWORD *)v378;
                                                                                          if ( !v377 )
                                                                                          {
                                                                                            v422 = 0;
LABEL_1048:
                                                                                            v13 = (*(_DWORD *)v378)-- == 1;
                                                                                            if ( v13 )
                                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v378 + 8) + 48LL))(v378);
LABEL_1050:
                                                                                            v384 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, _DWORD *))(qword_180011940 + 40);
                                                                                            v385 = v435;
                                                                                            v386 = 1;
                                                                                            if ( v435
                                                                                              && (++*v435,
                                                                                                  (v387 = v435) != 0) )
                                                                                            {
                                                                                              ++*v435;
                                                                                              v386 = 0;
                                                                                              v388 = v451;
                                                                                              if ( !v451 )
                                                                                              {
LABEL_1056:
                                                                                                v389 = v8[23];
                                                                                                if ( v389 )
                                                                                                {
                                                                                                  ++*(_DWORD *)v389;
                                                                                                  if ( !v388 )
                                                                                                  {
                                                                                                    v390 = 0;
LABEL_1066:
                                                                                                    v13 = (*(_DWORD *)v389)-- == 1;
                                                                                                    if ( v13 )
                                                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v389 + 8) + 48LL))(v389);
LABEL_1068:
                                                                                                    if ( v387 && v390 )
                                                                                                    {
                                                                                                      v391 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v387, v390);
                                                                                                      v13 = (*v387)-- == 1;
                                                                                                      if ( v13 )
LABEL_1074:
                                                                                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v387 + 1) + 48LL))(v387);
LABEL_1075:
                                                                                                      if ( v390 )
                                                                                                      {
                                                                                                        v13 = (*(_DWORD *)v390)-- == 1;
                                                                                                        if ( v13 )
                                                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v390 + 8) + 48LL))(v390);
                                                                                                      }
                                                                                                      v392 = (_DWORD *)v8[2];
                                                                                                      if ( v392 )
                                                                                                        ++*v392;
                                                                                                      v19 = 1;
                                                                                                      v393 = v384(1, 3, v385, v391, v392);
                                                                                                      v6 = 0;
                                                                                                      v394 = v430(0, v422, 1, 0, v393, 0);
                                                                                                      if ( !v394 )
                                                                                                        goto LABEL_356;
                                                                                                      v395 = v394;
                                                                                                      v396 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v394);
                                                                                                      v13 = (*(_DWORD *)v395)-- == 1;
                                                                                                      if ( v13 )
                                                                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v395 + 8) + 48LL))(v395);
                                                                                                      if ( v396 == -1 )
                                                                                                        goto LABEL_355;
                                                                                                      if ( !v396 )
                                                                                                        goto LABEL_1125;
                                                                                                      v429 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                                                                                      v397 = v438;
                                                                                                      if ( v438 )
                                                                                                        ++*v438;
                                                                                                      v398 = v8[13];
                                                                                                      if ( v398 )
                                                                                                      {
                                                                                                        ++*(_DWORD *)v398;
                                                                                                        if ( !v397 )
                                                                                                        {
                                                                                                          v370 = 0;
LABEL_1097:
                                                                                                          v13 = (*(_DWORD *)v398)-- == 1;
                                                                                                          if ( v13 )
                                                                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v398 + 8) + 48LL))(v398);
LABEL_1099:
                                                                                                          v379 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                                                                                                          v380 = v435;
                                                                                                          if ( v435 )
                                                                                                            ++*v435;
                                                                                                          v381 = v451;
                                                                                                          if ( v451 )
                                                                                                            ++*v451;
                                                                                                          v382 = v8[23];
                                                                                                          if ( v382 )
                                                                                                          {
                                                                                                            ++*(_DWORD *)v382;
                                                                                                            if ( v381 )
                                                                                                            {
LABEL_1040:
                                                                                                              v383 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v381, v382);
                                                                                                              v13 = (*v381)-- == 1;
                                                                                                              if ( v13 )
                                                                                                                goto LABEL_1041;
                                                                                                              goto LABEL_1109;
                                                                                                            }
LABEL_1105:
                                                                                                            v383 = 0;
                                                                                                            v13 = (*(_DWORD *)v382)-- == 1;
                                                                                                            if ( v13 )
                                                                                                              goto LABEL_1111;
                                                                                                            goto LABEL_1112;
                                                                                                          }
LABEL_1107:
                                                                                                          v383 = 0;
                                                                                                          if ( !v381 )
                                                                                                            goto LABEL_1116;
                                                                                                          v13 = (*v381)-- == 1;
                                                                                                          if ( v13 )
                                                                                                          {
LABEL_1041:
                                                                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v381 + 1) + 48LL))(v381);
                                                                                                            if ( !v382 )
                                                                                                              goto LABEL_1112;
LABEL_1110:
                                                                                                            v13 = (*(_DWORD *)v382)-- == 1;
                                                                                                            if ( v13 )
LABEL_1111:
                                                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v382 + 8) + 48LL))(v382);
LABEL_1112:
                                                                                                            if ( v380 && v383 )
                                                                                                            {
                                                                                                              v399 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v380, v383);
                                                                                                              v13 = (*v380)-- == 1;
                                                                                                              if ( !v13 )
                                                                                                                goto LABEL_1119;
                                                                                                              goto LABEL_1118;
                                                                                                            }
LABEL_1116:
                                                                                                            v399 = 0;
                                                                                                            if ( !v380 )
                                                                                                              goto LABEL_1119;
                                                                                                            v13 = (*v380)-- == 1;
                                                                                                            if ( !v13 )
                                                                                                              goto LABEL_1119;
LABEL_1118:
                                                                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v380 + 1) + 48LL))(v380);
LABEL_1119:
                                                                                                            if ( v383 )
                                                                                                            {
                                                                                                              v13 = (*(_DWORD *)v383)-- == 1;
                                                                                                              if ( v13 )
                                                                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v383 + 8) + 48LL))(v383);
                                                                                                            }
                                                                                                            v19 = 1;
                                                                                                            v400 = v379(1, 1, v399);
                                                                                                            v6 = 0;
                                                                                                            v401 = v429(0, v370, 1, 0, v400, 0);
                                                                                                            if ( !v401 )
                                                                                                              goto LABEL_356;
                                                                                                            v13 = (*(_DWORD *)v401)-- == 1;
                                                                                                            if ( v13 )
                                                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v401 + 8) + 48LL))(v401);
                                                                                                            goto LABEL_1125;
                                                                                                          }
LABEL_1109:
                                                                                                          if ( !v382 )
                                                                                                            goto LABEL_1112;
                                                                                                          goto LABEL_1110;
                                                                                                        }
                                                                                                        v370 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v397, v398);
                                                                                                        v13 = (*v397)-- == 1;
                                                                                                        if ( v13 )
                                                                                                        {
LABEL_1090:
                                                                                                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v397 + 1) + 48LL))(v397);
                                                                                                          if ( !v398 )
                                                                                                            goto LABEL_1099;
                                                                                                          goto LABEL_1097;
                                                                                                        }
                                                                                                      }
                                                                                                      else
                                                                                                      {
                                                                                                        v370 = 0;
                                                                                                        if ( !v397 )
                                                                                                          goto LABEL_1099;
                                                                                                        v13 = (*v397)-- == 1;
                                                                                                        if ( v13 )
                                                                                                          goto LABEL_1090;
                                                                                                      }
                                                                                                      if ( !v398 )
                                                                                                        goto LABEL_1099;
                                                                                                      goto LABEL_1097;
                                                                                                    }
LABEL_1072:
                                                                                                    v391 = 0;
                                                                                                    if ( !v386 )
                                                                                                    {
                                                                                                      v13 = (*v387)-- == 1;
                                                                                                      if ( v13 )
                                                                                                        goto LABEL_1074;
                                                                                                    }
                                                                                                    goto LABEL_1075;
                                                                                                  }
                                                                                                  v390 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v388, v389);
                                                                                                  v13 = (*v388)-- == 1;
                                                                                                  if ( v13 )
                                                                                                    goto LABEL_1059;
                                                                                                }
                                                                                                else
                                                                                                {
                                                                                                  v390 = 0;
                                                                                                  if ( !v388 )
                                                                                                    goto LABEL_1072;
                                                                                                  v13 = (*v388)-- == 1;
                                                                                                  if ( v13 )
                                                                                                  {
LABEL_1059:
                                                                                                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v388 + 1) + 48LL))(v388);
                                                                                                    if ( !v389 )
                                                                                                      goto LABEL_1068;
                                                                                                    goto LABEL_1066;
                                                                                                  }
                                                                                                }
                                                                                                if ( !v389 )
                                                                                                  goto LABEL_1068;
                                                                                                goto LABEL_1066;
                                                                                              }
                                                                                            }
                                                                                            else
                                                                                            {
                                                                                              v387 = 0;
                                                                                              v388 = v451;
                                                                                              if ( !v451 )
                                                                                                goto LABEL_1056;
                                                                                            }
                                                                                            ++*v388;
                                                                                            goto LABEL_1056;
                                                                                          }
                                                                                          v422 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                                   v377,
                                                                                                   v378);
                                                                                          v13 = (*v377)-- == 1;
                                                                                          if ( v13 )
                                                                                          {
LABEL_1025:
                                                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v377 + 1) + 48LL))(v377);
                                                                                            if ( !v378 )
                                                                                              goto LABEL_1050;
                                                                                            goto LABEL_1048;
                                                                                          }
                                                                                        }
                                                                                        else
                                                                                        {
                                                                                          v422 = 0;
                                                                                          if ( !v377 )
                                                                                            goto LABEL_1050;
                                                                                          v13 = (*v377)-- == 1;
                                                                                          if ( v13 )
                                                                                            goto LABEL_1025;
                                                                                        }
                                                                                        if ( !v378 )
                                                                                          goto LABEL_1050;
                                                                                        goto LABEL_1048;
                                                                                      }
                                                                                      v373 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                               v371,
                                                                                               v372);
                                                                                      v13 = (*v371)-- == 1;
                                                                                      if ( v13 )
                                                                                      {
LABEL_1006:
                                                                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v371 + 1) + 48LL))(v371);
                                                                                        if ( !v372 )
                                                                                          goto LABEL_1015;
                                                                                        goto LABEL_1013;
                                                                                      }
                                                                                    }
                                                                                    else
                                                                                    {
                                                                                      v373 = 0;
                                                                                      if ( !v371 )
                                                                                        goto LABEL_1015;
                                                                                      v13 = (*v371)-- == 1;
                                                                                      if ( v13 )
                                                                                        goto LABEL_1006;
                                                                                    }
                                                                                    if ( !v372 )
                                                                                      goto LABEL_1015;
                                                                                    goto LABEL_1013;
                                                                                  }
                                                                                  v354 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                                                                           v352,
                                                                                           v353);
                                                                                  v13 = (*v352)-- == 1;
                                                                                  if ( v13 )
                                                                                  {
LABEL_943:
                                                                                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v352 + 1) + 48LL))(v352);
                                                                                    if ( !v353 )
                                                                                      goto LABEL_1001;
                                                                                    goto LABEL_999;
                                                                                  }
                                                                                }
                                                                                else
                                                                                {
                                                                                  v354 = 0;
                                                                                  if ( !v352 )
                                                                                    goto LABEL_1001;
                                                                                  v13 = (*v352)-- == 1;
                                                                                  if ( v13 )
                                                                                    goto LABEL_943;
                                                                                }
                                                                                if ( !v353 )
                                                                                  goto LABEL_1001;
                                                                                goto LABEL_999;
                                                                              }
                                                                              v345 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                                       v343,
                                                                                       v344);
                                                                              v13 = (*v343)-- == 1;
                                                                              if ( v13 )
                                                                              {
LABEL_917:
                                                                                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v343 + 1) + 48LL))(v343);
                                                                                if ( !v344 )
                                                                                  goto LABEL_926;
                                                                                goto LABEL_924;
                                                                              }
                                                                            }
                                                                            else
                                                                            {
                                                                              v345 = 0;
                                                                              if ( !v343 )
                                                                                goto LABEL_926;
                                                                              v13 = (*v343)-- == 1;
                                                                              if ( v13 )
                                                                                goto LABEL_917;
                                                                            }
                                                                            if ( !v344 )
                                                                              goto LABEL_926;
                                                                            goto LABEL_924;
                                                                          }
                                                                          v339 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                                                                   v337,
                                                                                   v338);
                                                                          v13 = (*v337)-- == 1;
                                                                          if ( v13 )
                                                                          {
LABEL_884:
                                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v337 + 1) + 48LL))(v337);
                                                                            if ( !v338 )
                                                                              goto LABEL_912;
                                                                            goto LABEL_910;
                                                                          }
                                                                        }
                                                                        else
                                                                        {
                                                                          v339 = 0;
                                                                          if ( !v337 )
                                                                            goto LABEL_912;
                                                                          v13 = (*v337)-- == 1;
                                                                          if ( v13 )
                                                                            goto LABEL_884;
                                                                        }
                                                                        if ( !v338 )
                                                                          goto LABEL_912;
                                                                        goto LABEL_910;
                                                                      }
LABEL_863:
                                                                      v333 = 0;
                                                                      if ( v318 )
                                                                      {
                                                                        v13 = (*v318)-- == 1;
                                                                        if ( v13 )
                                                                          goto LABEL_865;
                                                                      }
                                                                      goto LABEL_866;
                                                                    }
LABEL_856:
                                                                    if ( !v320 )
                                                                      goto LABEL_859;
                                                                    goto LABEL_857;
                                                                  }
LABEL_807:
                                                                  v312 = 0;
                                                                  if ( !v307 )
                                                                  {
                                                                    v13 = (*v308)-- == 1;
                                                                    if ( v13 )
                                                                      goto LABEL_809;
                                                                  }
                                                                  goto LABEL_810;
                                                                }
                                                                v311 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                         v309,
                                                                         v310);
                                                                v13 = (*v309)-- == 1;
                                                                if ( v13 )
                                                                  goto LABEL_794;
                                                              }
                                                              else
                                                              {
                                                                v311 = 0;
                                                                if ( !v309 )
                                                                  goto LABEL_807;
                                                                v13 = (*v309)-- == 1;
                                                                if ( v13 )
                                                                {
LABEL_794:
                                                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v309 + 1) + 48LL))(v309);
                                                                  if ( !v310 )
                                                                    goto LABEL_803;
                                                                  goto LABEL_801;
                                                                }
                                                              }
                                                              if ( !v310 )
                                                                goto LABEL_803;
                                                              goto LABEL_801;
                                                            }
                                                          }
                                                          else
                                                          {
                                                            v308 = 0;
                                                            v309 = v451;
                                                            if ( !v451 )
                                                              goto LABEL_791;
                                                          }
                                                          ++*v309;
                                                          goto LABEL_791;
                                                        }
                                                        v420 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                                 v303,
                                                                 v304);
                                                        v13 = (*v303)-- == 1;
                                                        if ( v13 )
                                                        {
LABEL_772:
                                                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v303 + 1) + 48LL))(v303);
                                                          if ( !v304 )
                                                            goto LABEL_785;
                                                          goto LABEL_783;
                                                        }
                                                      }
                                                      else
                                                      {
                                                        v420 = 0;
                                                        if ( !v303 )
                                                          goto LABEL_785;
                                                        v13 = (*v303)-- == 1;
                                                        if ( v13 )
                                                          goto LABEL_772;
                                                      }
                                                      if ( !v304 )
                                                        goto LABEL_785;
                                                      goto LABEL_783;
                                                    }
                                                    v293 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                             v291,
                                                             v292);
                                                    v13 = (*v291)-- == 1;
                                                    if ( v13 )
                                                    {
LABEL_740:
                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v291 + 1) + 48LL))(v291);
                                                      if ( !v292 )
                                                        goto LABEL_758;
                                                      goto LABEL_756;
                                                    }
                                                  }
                                                  else
                                                  {
                                                    v293 = 0;
                                                    if ( !v291 )
                                                      goto LABEL_758;
                                                    v13 = (*v291)-- == 1;
                                                    if ( v13 )
                                                      goto LABEL_740;
                                                  }
                                                  if ( !v292 )
                                                    goto LABEL_758;
                                                  goto LABEL_756;
                                                }
                                                v287 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                         v285,
                                                         v286);
                                                v13 = (*v285)-- == 1;
                                                if ( v13 )
                                                {
LABEL_723:
                                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v285 + 1) + 48LL))(v285);
                                                  if ( !v286 )
                                                    goto LABEL_732;
                                                  goto LABEL_730;
                                                }
                                              }
                                              else
                                              {
                                                v287 = 0;
                                                if ( !v285 )
                                                  goto LABEL_732;
                                                v13 = (*v285)-- == 1;
                                                if ( v13 )
                                                  goto LABEL_723;
                                              }
                                              if ( !v286 )
                                                goto LABEL_732;
                                              goto LABEL_730;
                                            }
                                            v284 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                     v282,
                                                     v283);
                                            v13 = (*v282)-- == 1;
                                            if ( v13 )
                                            {
LABEL_709:
                                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v282 + 1) + 48LL))(v282);
                                              if ( !v283 )
                                                goto LABEL_718;
                                              goto LABEL_716;
                                            }
                                          }
                                          else
                                          {
                                            v284 = 0;
                                            if ( !v282 )
                                              goto LABEL_718;
                                            v13 = (*v282)-- == 1;
                                            if ( v13 )
                                              goto LABEL_709;
                                          }
                                          if ( !v283 )
                                            goto LABEL_718;
                                          goto LABEL_716;
                                        }
                                        v419 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(
                                                 v278,
                                                 v279);
                                        v13 = (*v278)-- == 1;
                                        if ( v13 )
                                        {
LABEL_693:
                                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v278 + 1) + 48LL))(v278);
                                          if ( !v279 )
                                            goto LABEL_702;
                                          goto LABEL_700;
                                        }
                                      }
                                      else
                                      {
                                        v419 = 0;
                                        if ( !v278 )
                                          goto LABEL_702;
                                        v13 = (*v278)-- == 1;
                                        if ( v13 )
                                          goto LABEL_693;
                                      }
                                      if ( !v279 )
                                        goto LABEL_702;
                                      goto LABEL_700;
                                    }
                                    v272 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                             v270,
                                             v271);
                                    v13 = (*v270)-- == 1;
                                    if ( v13 )
                                    {
LABEL_675:
                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v270 + 1) + 48LL))(v270);
                                      if ( !v271 )
                                        goto LABEL_684;
                                      goto LABEL_682;
                                    }
                                  }
                                  else
                                  {
                                    v272 = 0;
                                    if ( !v270 )
                                      goto LABEL_684;
                                    v13 = (*v270)-- == 1;
                                    if ( v13 )
                                      goto LABEL_675;
                                  }
                                  if ( !v271 )
                                    goto LABEL_684;
                                  goto LABEL_682;
                                }
                                v263 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(
                                         v261,
                                         v262);
                                v13 = (*v261)-- == 1;
                                if ( v13 )
                                {
LABEL_655:
                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v261 + 1) + 48LL))(v261);
                                  if ( !v262 )
                                    goto LABEL_664;
                                  goto LABEL_662;
                                }
                              }
                              else
                              {
                                v263 = 0;
                                if ( !v261 )
                                  goto LABEL_664;
                                v13 = (*v261)-- == 1;
                                if ( v13 )
                                  goto LABEL_655;
                              }
                              if ( !v262 )
                                goto LABEL_664;
                              goto LABEL_662;
                            }
                            v254 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v252, v253);
                            v13 = (*v252)-- == 1;
                            if ( v13 )
                            {
LABEL_635:
                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v252 + 1) + 48LL))(v252);
                              if ( !v253 )
                                goto LABEL_644;
                              goto LABEL_642;
                            }
                          }
                          else
                          {
                            v254 = 0;
                            if ( !v252 )
                              goto LABEL_644;
                            v13 = (*v252)-- == 1;
                            if ( v13 )
                              goto LABEL_635;
                          }
                          if ( !v253 )
                            goto LABEL_644;
                          goto LABEL_642;
                        }
                        v245 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v243, v244);
                        v13 = (*v243)-- == 1;
                        if ( v13 )
                        {
LABEL_613:
                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v243 + 1) + 48LL))(v243);
                          if ( !v244 )
                            goto LABEL_624;
                          goto LABEL_622;
                        }
                      }
                      else
                      {
                        v245 = 0;
                        if ( !v243 )
                          goto LABEL_624;
                        v13 = (*v243)-- == 1;
                        if ( v13 )
                          goto LABEL_613;
                      }
                      if ( !v244 )
                        goto LABEL_624;
                      goto LABEL_622;
                    }
                    v159 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v157, v158);
                    v13 = (*v157)-- == 1;
                    if ( v13 )
                    {
LABEL_348:
                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v157 + 1) + 48LL))(v157);
                      if ( !v158 )
                        goto LABEL_582;
                      goto LABEL_580;
                    }
                  }
                  else
                  {
                    v159 = 0;
                    if ( !v157 )
                      goto LABEL_582;
                    v13 = (*v157)-- == 1;
                    if ( v13 )
                      goto LABEL_348;
                  }
                  if ( !v158 )
                    goto LABEL_582;
                  goto LABEL_580;
                }
LABEL_552:
                v6 = *(_DWORD **)(qword_180011940 + 224);
                if ( v6 )
                  ++*v6;
                v19 = 2 - (v6 == 0);
                v162 = v434;
                if ( !v434 )
                  goto LABEL_359;
LABEL_357:
                v13 = (*v162)-- == 1;
                if ( v13 )
                  (*(void (**)(void))(*((_QWORD *)v162 + 1) + 48LL))();
                goto LABEL_359;
              }
            }
LABEL_355:
            v6 = 0;
            goto LABEL_356;
          }
          v52 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v50, v51);
          v13 = (*v50)-- == 1;
          if ( v13 )
          {
LABEL_88:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v50 + 1) + 48LL))(v50);
            if ( !v51 )
              goto LABEL_104;
            goto LABEL_102;
          }
        }
        else
        {
          v52 = 0;
          if ( !v50 )
            goto LABEL_104;
          v13 = (*v50)-- == 1;
          if ( v13 )
            goto LABEL_88;
        }
        if ( !v51 )
          goto LABEL_104;
        goto LABEL_102;
      }
      v38 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v36, v37);
      v13 = (*v36)-- == 1;
      if ( v13 )
      {
LABEL_57:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v36 + 1) + 48LL))(v36);
        if ( !v37 )
          goto LABEL_78;
        goto LABEL_76;
      }
    }
    else
    {
      v38 = 0;
      if ( !v36 )
        goto LABEL_78;
      v13 = (*v36)-- == 1;
      if ( v13 )
        goto LABEL_57;
    }
    if ( !v37 )
      goto LABEL_78;
    goto LABEL_76;
  }
  v39 = v438;
  if ( !v438 )
    goto LABEL_355;
  ++*v438;
  v40 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v39);
  v13 = (*v39)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v39 + 1) + 48LL))(v39);
  if ( v40 == -1 )
    goto LABEL_355;
  if ( v40 )
  {
    v53 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v54 = v438;
    if ( v438 )
      ++*v438;
    v55 = v8[5];
    if ( v55 )
    {
      ++*(_DWORD *)v55;
      if ( !v54 )
      {
        v56 = 0;
LABEL_151:
        v13 = (*(_DWORD *)v55)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
LABEL_153:
        v73 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        v74 = (_DWORD *)v8[4];
        if ( v74 )
          ++*v74;
        v19 = 1;
        v75 = v73(1, 1);
        v6 = 0;
        v76 = v53(0, v56, 1, 0, v75, 0);
        if ( !v76 )
          goto LABEL_356;
        v77 = (_DWORD *)v76;
        v78 = v441;
        v441 = (_DWORD *)v76;
        if ( v78 )
        {
          v13 = (*v78)-- == 1;
          if ( v13 )
            (*(void (**)(void))(*((_QWORD *)v78 + 1) + 48LL))();
          v77 = v441;
          if ( !v441 )
            goto LABEL_355;
        }
        ++*v77;
        v79 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v77);
        v13 = (*v77)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v77 + 1) + 48LL))(v77);
        if ( v79 == -1 )
          goto LABEL_355;
        if ( !v79 )
          goto LABEL_552;
        v80 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v81 = v434;
        if ( v434 )
          ++*v434;
        v82 = v8[6];
        if ( v82 )
        {
          ++*(_DWORD *)v82;
          if ( !v81 )
          {
            v83 = 0;
            goto LABEL_539;
          }
          v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v81, v82);
          v13 = (*v81)-- == 1;
          if ( v13 )
            goto LABEL_169;
        }
        else
        {
          v83 = 0;
          if ( !v81 )
          {
LABEL_541:
            v225 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            if ( v435 )
              ++*v435;
            if ( v441 )
              ++*v441;
            if ( v437 )
              ++*v437;
            if ( v438 )
              ++*v438;
            v19 = 1;
            v226 = v225(1, 4);
            v6 = 0;
            v227 = v80(0, v83, 1, 0, v226, 0);
            if ( !v227 )
              goto LABEL_356;
            v13 = (*(_DWORD *)v227)-- == 1;
            if ( v13 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v227 + 8) + 48LL))(v227);
            goto LABEL_552;
          }
          v13 = (*v81)-- == 1;
          if ( v13 )
          {
LABEL_169:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v81 + 1) + 48LL))(v81);
            if ( !v82 )
              goto LABEL_541;
LABEL_539:
            v13 = (*(_DWORD *)v82)-- == 1;
            if ( v13 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
            goto LABEL_541;
          }
        }
        if ( !v82 )
          goto LABEL_541;
        goto LABEL_539;
      }
      v56 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v54, v55);
      v13 = (*v54)-- == 1;
      if ( v13 )
      {
LABEL_99:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v54 + 1) + 48LL))(v54);
        if ( !v55 )
          goto LABEL_153;
        goto LABEL_151;
      }
    }
    else
    {
      v56 = 0;
      if ( !v54 )
        goto LABEL_153;
      v13 = (*v54)-- == 1;
      if ( v13 )
        goto LABEL_99;
    }
    if ( !v55 )
      goto LABEL_153;
    goto LABEL_151;
  }
  v41 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v42 = v434;
  if ( v434 )
    ++*v434;
  v43 = v8[7];
  if ( !v43 )
  {
    v44 = 0;
    if ( !v42 )
      goto LABEL_137;
    v13 = (*v42)-- == 1;
    if ( v13 )
    {
LABEL_69:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v42 + 1) + 48LL))(v42);
      if ( !v43 )
        goto LABEL_137;
      goto LABEL_135;
    }
LABEL_128:
    if ( !v43 )
      goto LABEL_137;
    goto LABEL_135;
  }
  ++*(_DWORD *)v43;
  if ( v42 )
  {
    v44 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v42, v43);
    v13 = (*v42)-- == 1;
    if ( v13 )
      goto LABEL_69;
    goto LABEL_128;
  }
  v44 = 0;
LABEL_135:
  v13 = (*(_DWORD *)v43)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v43 + 8) + 48LL))(v43);
LABEL_137:
  v65 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v435 )
    ++*v435;
  v19 = 1;
  v66 = v65(1, 1);
  v6 = 0;
  v67 = v41(0, v44, 1, 0, v66, 0);
  if ( !v67 )
    goto LABEL_356;
  v68 = v442;
  v442 = (_DWORD *)v67;
  if ( v68 )
  {
    v13 = (*v68)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v68 + 1) + 48LL))();
  }
  v69 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v70 = v434;
  if ( v434 )
    ++*v434;
  v71 = v8[8];
  if ( !v71 )
  {
    v72 = 0;
    if ( !v70 )
      goto LABEL_178;
    v13 = (*v70)-- == 1;
    if ( v13 )
    {
LABEL_148:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v70 + 1) + 48LL))(v70);
      if ( !v71 )
        goto LABEL_178;
      goto LABEL_176;
    }
LABEL_173:
    if ( !v71 )
      goto LABEL_178;
    goto LABEL_176;
  }
  ++*(_DWORD *)v71;
  if ( v70 )
  {
    v72 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v70, v71);
    v13 = (*v70)-- == 1;
    if ( v13 )
      goto LABEL_148;
    goto LABEL_173;
  }
  v72 = 0;
LABEL_176:
  v13 = (*(_DWORD *)v71)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v71 + 8) + 48LL))(v71);
LABEL_178:
  v84 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v437 )
    ++*v437;
  v19 = 1;
  v85 = v84(1, 1);
  v6 = 0;
  v86 = v69(0, v72, 1, 0, v85, 0);
  if ( !v86 )
    goto LABEL_356;
  v87 = v443;
  v443 = (_DWORD *)v86;
  if ( v87 )
  {
    v13 = (*v87)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v87 + 1) + 48LL))();
  }
  v88 = v442;
  if ( !v442 )
    goto LABEL_355;
  ++*v442;
  v89 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v88);
  if ( !v89 )
    goto LABEL_355;
  v90 = (_DWORD *)v89;
  v13 = (*v88)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v88 + 1) + 48LL))(v88);
  v91 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v90);
  v460 = v90;
  if ( v91 )
  {
    while ( 1 )
    {
      v92 = v444;
      v444 = (_DWORD *)v91;
      if ( v92 )
      {
        v13 = (*v92)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v92 + 1) + 48LL))();
      }
      v93 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v94 = v8[9];
      if ( v94 )
      {
        ++*(_DWORD *)v94;
        v95 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v94, 1);
        v13 = (*(_DWORD *)v94)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v94 + 8) + 48LL))(v94);
      }
      else
      {
        v95 = 0;
      }
      v96 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v97 = v444;
      if ( v444 )
        ++*v444;
      v98 = v8[10];
      if ( !v98 )
        break;
      ++*(_DWORD *)v98;
      if ( v97 )
      {
        v99 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v97, v98);
        v13 = (*v97)-- == 1;
        if ( !v13 )
          goto LABEL_207;
LABEL_203:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v97 + 1) + 48LL))(v97);
        if ( !v98 )
          goto LABEL_212;
        goto LABEL_210;
      }
      v99 = 0;
LABEL_210:
      v13 = (*(_DWORD *)v98)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v98 + 8) + 48LL))(v98);
LABEL_212:
      LODWORD(v100) = 1;
      v101 = v96(1, 1, v99);
      v102 = v93(0, v95, 1, 0, v101, 0);
      if ( !v102 )
        goto LABEL_351;
      v103 = v445;
      v445 = (_DWORD *)v102;
      if ( v103 )
      {
        v13 = (*v103)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v103 + 1) + 48LL))();
      }
      v104 = v444;
      if ( v444 )
        ++*v444;
      v105 = v8[11];
      if ( !v105 )
      {
        v106 = 0;
        if ( !v104 )
          goto LABEL_230;
        v13 = (*v104)-- == 1;
        if ( !v13 )
        {
LABEL_225:
          if ( !v105 )
            goto LABEL_230;
          goto LABEL_228;
        }
        goto LABEL_221;
      }
      ++*(_DWORD *)v105;
      if ( v104 )
      {
        v106 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v104, v105);
        v13 = (*v104)-- == 1;
        if ( !v13 )
          goto LABEL_225;
LABEL_221:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v104 + 1) + 48LL))(v104);
        if ( !v105 )
          goto LABEL_230;
        goto LABEL_228;
      }
      v106 = 0;
LABEL_228:
      v13 = (*(_DWORD *)v105)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v105 + 8) + 48LL))(v105);
LABEL_230:
      v107 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
      v108 = (_DWORD *)v8[12];
      if ( v108 )
        ++*v108;
      v109 = v107(v108, 30);
      v110 = v109;
      if ( v106 && v109 )
      {
        v111 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v106, v109);
        v13 = (*(_DWORD *)v106)-- == 1;
        if ( v13 )
          goto LABEL_238;
      }
      else
      {
        v111 = 0;
        if ( v106 )
        {
          v13 = (*(_DWORD *)v106)-- == 1;
          if ( v13 )
LABEL_238:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v106 + 8) + 48LL))(v106);
        }
      }
      if ( v110 )
      {
        v13 = (*(_DWORD *)v110)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v110 + 8) + 48LL))(v110);
      }
      if ( !v111 )
        goto LABEL_351;
      v112 = v446;
      v446 = (_DWORD *)v111;
      if ( v112 )
      {
        v13 = (*v112)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v112 + 1) + 48LL))();
      }
      v113 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v114 = v437;
      if ( v437 )
        ++*v437;
      v115 = v8[13];
      if ( !v115 )
      {
        v453 = 0;
        if ( !v114 )
          goto LABEL_260;
        v13 = (*v114)-- == 1;
        if ( !v13 )
        {
LABEL_255:
          if ( !v115 )
            goto LABEL_260;
          goto LABEL_258;
        }
        goto LABEL_251;
      }
      ++*(_DWORD *)v115;
      if ( v114 )
      {
        v453 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v114, v115);
        v13 = (*v114)-- == 1;
        if ( !v13 )
          goto LABEL_255;
LABEL_251:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v114 + 1) + 48LL))(v114);
        if ( !v115 )
          goto LABEL_260;
        goto LABEL_258;
      }
      v453 = 0;
LABEL_258:
      v13 = (*(_DWORD *)v115)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v115 + 8) + 48LL))(v115);
LABEL_260:
      v116 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v117 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_180011940 + 48);
      v118 = v8[14];
      if ( v118 )
      {
        ++*(_DWORD *)v118;
        v461 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v118, 1);
        v13 = (*(_DWORD *)v118)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v118 + 8) + 48LL))(v118);
      }
      else
      {
        v461 = 0;
      }
      v458 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *, __int64, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *))(qword_180011940 + 40);
      v119 = (_DWORD *)v8[15];
      if ( v119 )
        ++*v119;
      v120 = v445;
      if ( v445 )
        ++*v445;
      v456 = v120;
      v457 = (__int64)v119;
      v121 = (_DWORD *)v8[16];
      if ( v121 )
        ++*v121;
      v455 = (__int64)v121;
      v122 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v123 = v8[9];
      v423 = v113;
      v417 = v116;
      if ( v123 )
      {
        ++*(_DWORD *)v123;
        v124 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v123, 1);
        v13 = (*(_DWORD *)v123)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v123 + 8) + 48LL))(v123);
      }
      else
      {
        v124 = 0;
      }
      v125 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v126 = v446;
      if ( v446 )
        ++*v446;
      v127 = v8[16];
      if ( !v127 )
      {
        v128 = 0;
        if ( !v126 )
          goto LABEL_288;
        v13 = (*v126)-- == 1;
        if ( !v13 )
        {
LABEL_283:
          if ( !v127 )
            goto LABEL_288;
          goto LABEL_286;
        }
        goto LABEL_279;
      }
      ++*(_DWORD *)v127;
      if ( v126 )
      {
        v128 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v126, v127);
        v13 = (*v126)-- == 1;
        if ( !v13 )
          goto LABEL_283;
LABEL_279:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v126 + 1) + 48LL))(v126);
        if ( !v127 )
          goto LABEL_288;
        goto LABEL_286;
      }
      v128 = 0;
LABEL_286:
      v13 = (*(_DWORD *)v127)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v127 + 8) + 48LL))(v127);
LABEL_288:
      v129 = v125(1, 1, v128);
      v130 = v122(0, v124, 1, 0, v129, 0);
      v131 = (_DWORD *)v8[17];
      if ( v131 )
        ++*v131;
      v132 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v133 = v8[9];
      v459 = v117;
      v454 = (_DWORD *)v130;
      if ( v133 )
      {
        ++*(_DWORD *)v133;
        v134 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v133, 1);
        v13 = (*(_DWORD *)v133)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v133 + 8) + 48LL))(v133);
      }
      else
      {
        v134 = 0;
      }
      v135 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v136 = v446;
      if ( v446 )
        ++*v446;
      v137 = v8[17];
      if ( !v137 )
      {
        v138 = 0;
        if ( !v136 )
          goto LABEL_308;
        v13 = (*v136)-- == 1;
        if ( !v13 )
        {
LABEL_303:
          if ( !v137 )
            goto LABEL_308;
          goto LABEL_306;
        }
        goto LABEL_299;
      }
      ++*(_DWORD *)v137;
      if ( v136 )
      {
        v138 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v136, v137);
        v13 = (*v136)-- == 1;
        if ( !v13 )
          goto LABEL_303;
LABEL_299:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v136 + 1) + 48LL))(v136);
        if ( !v137 )
          goto LABEL_308;
        goto LABEL_306;
      }
      v138 = 0;
LABEL_306:
      v13 = (*(_DWORD *)v137)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v137 + 8) + 48LL))(v137);
LABEL_308:
      v139 = v135(1, 1, v138);
      v140 = v132(0, v134, 1, 0, v139, 0);
      v141 = (_DWORD *)v8[18];
      if ( v141 )
        ++*v141;
      v142 = v443;
      v143 = v454;
      if ( v443 )
        ++*v443;
      v144 = v458(3, 4, v457, v456, v455, v143, v131, v140, v141, v142);
      LODWORD(v100) = 1;
      v145 = v459(0, v461, 0, 1, 0, v144);
      v146 = v417(1, 1, v145);
      v147 = v423(0, v453, 1, 0, v146, 0);
      if ( !v147 )
        goto LABEL_351;
      v13 = (*(_DWORD *)v147)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v147 + 8) + 48LL))(v147);
      v148 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v149 = v434;
      if ( v434 )
        ++*v434;
      v150 = v8[19];
      if ( !v150 )
      {
        v151 = 0;
        if ( !v149 )
          goto LABEL_329;
        v13 = (*v149)-- == 1;
        if ( !v13 )
        {
LABEL_324:
          if ( !v150 )
            goto LABEL_329;
          goto LABEL_327;
        }
        goto LABEL_320;
      }
      ++*(_DWORD *)v150;
      if ( v149 )
      {
        v151 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v149, v150);
        v13 = (*v149)-- == 1;
        if ( !v13 )
          goto LABEL_324;
LABEL_320:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v149 + 1) + 48LL))(v149);
        if ( !v150 )
          goto LABEL_329;
        goto LABEL_327;
      }
      v151 = 0;
LABEL_327:
      v13 = (*(_DWORD *)v150)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v150 + 8) + 48LL))(v150);
LABEL_329:
      v152 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
      if ( v435 )
        ++*v435;
      if ( v445 )
        ++*v445;
      LODWORD(v100) = 1;
      v153 = v152(1, 2);
      v154 = v148(0, v151, 1, 0, v153, 0);
      if ( !v154 )
        goto LABEL_351;
      v13 = (*(_DWORD *)v154)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v154 + 8) + 48LL))(v154);
      v91 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v460);
      if ( !v91 )
        goto LABEL_350;
    }
    v99 = 0;
    if ( !v97 )
      goto LABEL_212;
    v13 = (*v97)-- == 1;
    if ( !v13 )
    {
LABEL_207:
      if ( !v98 )
        goto LABEL_212;
      goto LABEL_210;
    }
    goto LABEL_203;
  }
LABEL_350:
  v100 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
LABEL_351:
  v160 = v460;
  v13 = (*v460)-- == 1;
  if ( v13 )
    (*(void (**)(void))(*((_QWORD *)v160 + 1) + 48LL))();
  v19 = 1;
  if ( v100 )
    goto LABEL_355;
  v161 = 1;
  v181 = v442;
  if ( !v442 )
    goto LABEL_355;
  ++*v442;
  v182 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v181);
  if ( !v182 )
    goto LABEL_355;
  v183 = (_DWORD *)v182;
  v13 = (*v181)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v181 + 1) + 48LL))(v181);
  v184 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v183);
  if ( v184 )
  {
    v424 = v183;
    v185 = v444;
    v444 = (_DWORD *)v184;
    if ( v185 )
      goto LABEL_435;
    while ( 1 )
    {
      v187 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v188 = v8[9];
      if ( v188 )
      {
        ++*(_DWORD *)v188;
        v189 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v431, v188, 1);
        v13 = (*(_DWORD *)v188)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v188 + 8) + 48LL))(v188);
      }
      else
      {
        v189 = 0;
      }
      v190 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v191 = v444;
      if ( v444 )
        ++*v444;
      v192 = v8[10];
      if ( !v192 )
        break;
      ++*(_DWORD *)v192;
      if ( v191 )
      {
        v193 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v191, v192);
        v13 = (*v191)-- == 1;
        if ( !v13 )
          goto LABEL_450;
LABEL_446:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v191 + 1) + 48LL))(v191);
        if ( !v192 )
          goto LABEL_455;
        goto LABEL_453;
      }
      v193 = 0;
LABEL_453:
      v13 = (*(_DWORD *)v192)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v192 + 8) + 48LL))(v192);
LABEL_455:
      v194 = v190(1, 1, v193);
      v195 = v187(0, v189, 1, 0, v194, 0);
      if ( !v195 )
      {
        v19 = 1;
        v183 = v424;
        v13 = (*v424)-- == 1;
        if ( v13 )
          goto LABEL_559;
        goto LABEL_560;
      }
      v196 = v445;
      v445 = (_DWORD *)v195;
      v183 = v424;
      if ( v196 )
      {
        v13 = (*v196)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v196 + 1) + 48LL))();
      }
      v197 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v198 = v435;
      if ( v435 )
        ++*v435;
      v199 = v8[20];
      if ( !v199 )
      {
        v200 = 0;
        if ( !v198 )
          goto LABEL_473;
        v13 = (*v198)-- == 1;
        if ( !v13 )
        {
LABEL_468:
          if ( !v199 )
            goto LABEL_473;
          goto LABEL_471;
        }
        goto LABEL_464;
      }
      ++*(_DWORD *)v199;
      if ( v198 )
      {
        v200 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v198, v199);
        v13 = (*v198)-- == 1;
        if ( !v13 )
          goto LABEL_468;
LABEL_464:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v198 + 1) + 48LL))(v198);
        if ( !v199 )
          goto LABEL_473;
        goto LABEL_471;
      }
      v200 = 0;
LABEL_471:
      v13 = (*(_DWORD *)v199)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v199 + 8) + 48LL))(v199);
LABEL_473:
      v201 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
      if ( v445 )
        ++*v445;
      v202 = v201(1, 1);
      v203 = v197(0, v200, 1, 0, v202, 0);
      if ( !v203 )
        goto LABEL_558;
      v204 = (_DWORD *)v203;
      v205 = v447;
      v447 = (_DWORD *)v203;
      if ( v205 )
      {
        v13 = (*v205)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v205 + 1) + 48LL))();
        v204 = v447;
        if ( !v447 )
          goto LABEL_558;
      }
      ++*v204;
      v206 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v204);
      if ( v206 < 0 )
        goto LABEL_558;
      if ( v206 )
      {
        v13 = (*v204)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v204 + 1) + 48LL))(v204);
        v207 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v208 = v434;
        if ( v434 )
          ++*v434;
        v209 = *v8;
        if ( *v8 )
        {
          ++*(_DWORD *)v209;
          if ( v208 )
          {
            v210 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v208, v209);
            v13 = (*v208)-- == 1;
            if ( v13 )
              goto LABEL_489;
LABEL_493:
            if ( !v209 )
              goto LABEL_498;
          }
          else
          {
            v210 = 0;
          }
        }
        else
        {
          v210 = 0;
          if ( !v208 )
            goto LABEL_498;
          v13 = (*v208)-- == 1;
          if ( !v13 )
            goto LABEL_493;
LABEL_489:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v208 + 1) + 48LL))(v208);
          if ( !v209 )
          {
LABEL_498:
            v211 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            if ( v435 )
              ++*v435;
            if ( v447 )
              ++*v447;
            v212 = (_DWORD *)v8[2];
            if ( v212 )
              ++*v212;
            v213 = v211(1, 3);
            v214 = v207(0, v210, 1, 0, v213, 0);
            if ( !v214 )
              goto LABEL_558;
            v204 = (_DWORD *)v214;
            if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v214) < 0 )
              goto LABEL_558;
            goto LABEL_506;
          }
        }
        v13 = (*(_DWORD *)v209)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v209 + 8) + 48LL))(v209);
        goto LABEL_498;
      }
LABEL_506:
      v215 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v204);
      v13 = (*v204)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v204 + 1) + 48LL))(v204);
      if ( !v215 )
        goto LABEL_433;
      if ( v215 == -1 )
        goto LABEL_558;
      v216 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v217 = v438;
      if ( v438 )
        ++*v438;
      v218 = v8[13];
      if ( v218 )
      {
        ++*(_DWORD *)v218;
        if ( !v217 )
        {
          v219 = 0;
LABEL_522:
          v13 = (*(_DWORD *)v218)-- == 1;
          if ( v13 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v218 + 8) + 48LL))(v218);
          goto LABEL_524;
        }
        v219 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v217, v218);
        v13 = (*v217)-- == 1;
        if ( v13 )
          goto LABEL_515;
      }
      else
      {
        v219 = 0;
        if ( !v217 )
          goto LABEL_524;
        v13 = (*v217)-- == 1;
        if ( v13 )
        {
LABEL_515:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v217 + 1) + 48LL))(v217);
          if ( v218 )
            goto LABEL_522;
          goto LABEL_524;
        }
      }
      if ( v218 )
        goto LABEL_522;
LABEL_524:
      v220 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
      if ( v447 )
        ++*v447;
      v221 = v220(1, 1);
      v222 = v216(0, v219, 1, 0, v221, 0);
      if ( !v222 )
        goto LABEL_558;
      v13 = (*(_DWORD *)v222)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v222 + 8) + 48LL))(v222);
LABEL_433:
      v186 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v424);
      if ( !v186 )
        goto LABEL_556;
      v185 = v444;
      v444 = (_DWORD *)v186;
      if ( v185 )
      {
LABEL_435:
        v13 = (*v185)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v185 + 1) + 48LL))();
      }
    }
    v193 = 0;
    if ( !v191 )
      goto LABEL_455;
    v13 = (*v191)-- == 1;
    if ( !v13 )
    {
LABEL_450:
      if ( !v192 )
        goto LABEL_455;
      goto LABEL_453;
    }
    goto LABEL_446;
  }
LABEL_556:
  if ( !(*(__int64 (**)(void))(qword_180011940 + 296))() )
    v161 = 0;
LABEL_558:
  v19 = v161;
  v13 = (*v183)-- == 1;
  if ( v13 )
LABEL_559:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v183 + 1) + 48LL))(v183);
LABEL_560:
  if ( v19 )
    goto LABEL_355;
  v228 = v438;
  if ( !v438 )
    goto LABEL_619;
  ++*v438;
  v229 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v228);
  v13 = (*v228)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v228 + 1) + 48LL))(v228);
  if ( v229 == -1 )
  {
LABEL_619:
    v6 = 0;
    v19 = 1;
    v162 = v434;
    if ( !v434 )
      goto LABEL_359;
    goto LABEL_357;
  }
  if ( !v229 )
  {
LABEL_566:
    v6 = *(_DWORD **)(qword_180011940 + 224);
    if ( !v6 )
      goto LABEL_568;
    goto LABEL_567;
  }
  v294 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v295 = v438;
  if ( v438 )
    ++*v438;
  v296 = v8[5];
  if ( !v296 )
  {
    v297 = 0;
    if ( !v295 )
      goto LABEL_832;
    v13 = (*v295)-- == 1;
    if ( v13 )
    {
LABEL_753:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v295 + 1) + 48LL))(v295);
      if ( !v296 )
        goto LABEL_832;
      goto LABEL_830;
    }
LABEL_780:
    if ( !v296 )
      goto LABEL_832;
    goto LABEL_830;
  }
  ++*(_DWORD *)v296;
  if ( v295 )
  {
    v297 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v295, v296);
    v13 = (*v295)-- == 1;
    if ( v13 )
      goto LABEL_753;
    goto LABEL_780;
  }
  v297 = 0;
LABEL_830:
  v13 = (*(_DWORD *)v296)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v296 + 8) + 48LL))(v296);
LABEL_832:
  v322 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v323 = (_DWORD *)v8[4];
  if ( v323 )
    ++*v323;
  v19 = 1;
  v324 = v322(1, 1);
  v6 = 0;
  v325 = v294(0, v297, 1, 0, v324, 0);
  if ( !v325 )
    goto LABEL_356;
  v326 = (_DWORD *)v325;
  v327 = v441;
  v441 = (_DWORD *)v325;
  if ( v327 )
  {
    v13 = (*v327)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v327 + 1) + 48LL))();
    v326 = v441;
    if ( !v441 )
      goto LABEL_355;
  }
  ++*v326;
  v328 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v326);
  v13 = (*v326)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v326 + 1) + 48LL))(v326);
  if ( v328 == -1 )
    goto LABEL_355;
  if ( !v328 )
    goto LABEL_566;
  v329 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v330 = v434;
  if ( v434 )
    ++*v434;
  v331 = v8[6];
  if ( !v331 )
  {
    v332 = 0;
    if ( !v330 )
      goto LABEL_893;
    v13 = (*v330)-- == 1;
    if ( v13 )
    {
LABEL_848:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v330 + 1) + 48LL))(v330);
      if ( !v331 )
        goto LABEL_893;
      goto LABEL_891;
    }
LABEL_888:
    if ( !v331 )
      goto LABEL_893;
    goto LABEL_891;
  }
  ++*(_DWORD *)v331;
  if ( v330 )
  {
    v332 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v330, v331);
    v13 = (*v330)-- == 1;
    if ( v13 )
      goto LABEL_848;
    goto LABEL_888;
  }
  v332 = 0;
LABEL_891:
  v13 = (*(_DWORD *)v331)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v331 + 8) + 48LL))(v331);
LABEL_893:
  v340 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v435 )
    ++*v435;
  if ( v441 )
    ++*v441;
  if ( v437 )
    ++*v437;
  if ( v438 )
    ++*v438;
  v19 = 1;
  v341 = v340(1, 4);
  v6 = 0;
  v342 = v329(0, v332, 1, 0, v341, 0);
  if ( !v342 )
    goto LABEL_356;
  v13 = (*(_DWORD *)v342)-- == 1;
  if ( !v13 )
    goto LABEL_566;
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v342 + 8) + 48LL))(v342);
  v6 = *(_DWORD **)(qword_180011940 + 224);
  if ( v6 )
LABEL_567:
    ++*v6;
LABEL_568:
  v19 = 2;
  if ( !v6 )
    v19 = 1;
  v162 = v434;
  if ( v434 )
    goto LABEL_357;
LABEL_359:
  v163 = v435;
  if ( v435 )
  {
    v13 = (*v435)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v163 + 1) + 48LL))();
  }
  v164 = v436;
  if ( v436 )
  {
    v13 = (*v436)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v164 + 1) + 48LL))();
  }
  v165 = v437;
  if ( v437 )
  {
    v13 = (*v437)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v165 + 1) + 48LL))();
  }
  v166 = v438;
  if ( v438 )
  {
    v13 = (*v438)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v166 + 1) + 48LL))();
  }
  v167 = v439;
  if ( v439 )
  {
    v13 = (*v439)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v167 + 1) + 48LL))();
  }
  v168 = v440;
  if ( v440 )
  {
    v13 = (*v440)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v168 + 1) + 48LL))();
  }
  v169 = v441;
  if ( v441 )
  {
    v13 = (*v441)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v169 + 1) + 48LL))();
  }
  v170 = v442;
  if ( v442 )
  {
    v13 = (*v442)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v170 + 1) + 48LL))();
  }
  v171 = v443;
  if ( v443 )
  {
    v13 = (*v443)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v171 + 1) + 48LL))();
  }
  v172 = v444;
  if ( v444 )
  {
    v13 = (*v444)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v172 + 1) + 48LL))();
  }
  v173 = v445;
  if ( v445 )
  {
    v13 = (*v445)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v173 + 1) + 48LL))();
  }
  v174 = v446;
  if ( v446 )
  {
    v13 = (*v446)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v174 + 1) + 48LL))();
  }
  v175 = v447;
  if ( v447 )
  {
    v13 = (*v447)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v175 + 1) + 48LL))();
  }
  v176 = v448;
  if ( v448 )
  {
    v13 = (*v448)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v176 + 1) + 48LL))();
  }
  v177 = v449;
  if ( v449 )
  {
    v13 = (*v449)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v177 + 1) + 48LL))();
  }
  v178 = v450;
  if ( v450 )
  {
    v13 = (*v450)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v178 + 1) + 48LL))();
  }
  v179 = v451;
  if ( v451 && (v13 = *v451 == 1, --*v451, v13) )
  {
    (*(void (**)(void))(*((_QWORD *)v179 + 1) + 48LL))();
    v180 = v452;
    if ( !v452 )
    {
LABEL_411:
      if ( v19 )
        goto LABEL_412;
LABEL_417:
      if ( (*(__int64 (**)(void))(qword_180011940 + 296))() )
        (*(void (**)(void))(qword_180011940 + 288))();
      goto LABEL_419;
    }
  }
  else
  {
    v180 = v452;
    if ( !v452 )
      goto LABEL_411;
  }
  v13 = (*v180)-- == 1;
  if ( !v13 )
    goto LABEL_411;
  (*(void (**)(void))(*((_QWORD *)v180 + 1) + 48LL))();
  if ( !v19 )
    goto LABEL_417;
LABEL_412:
  if ( v19 == 1 )
  {
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_419:
  if ( v6 )
    return v6;
  v6 = *(_DWORD **)(qword_180011940 + 224);
  if ( v6 )
  {
    ++*v6;
    return v6;
  }
  return 0;
}


// 0x180008480 CardMasterMergeLogic__next_burn_group_id

void *__fastcall CardMasterMergeLogic__next_burn_group_id(void *frame, void *args)
{
  _QWORD *v4; // rdi
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  _QWORD *v6; // r13
  __int64 v7; // rax
  __int64 v8; // rbp
  _DWORD *v9; // rsi
  bool v10; // zf
  __int64 v11; // rax
  _DWORD *v12; // rcx
  __int64 v13; // rax
  __int64 (__fastcall *v14)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v15; // rsi
  __int64 v16; // r12
  __int64 (__fastcall *v17)(__int64, __int64, _DWORD *, __int64); // r15
  _DWORD *v18; // rsi
  __int64 v19; // rbx
  __int64 v20; // rdi
  __int64 v21; // rax
  __int64 v22; // rax
  __int64 v23; // rsi
  int v24; // edi
  _DWORD *v25; // rsi
  __int64 v26; // rdi
  int v27; // eax
  __int64 v28; // rbx
  int v29; // esi
  _QWORD *v30; // rbx
  __int64 v31; // rcx
  _DWORD *v32; // rcx
  _DWORD *v33; // rcx
  __int64 (__fastcall *v34)(__int64, _DWORD *, __int64); // r14
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, __int64, __int64, __int64); // rbp
  __int64 v36; // rdi
  __int64 v37; // rsi
  int v38; // edi
  _DWORD *v39; // rsi
  __int64 v40; // rcx
  _DWORD *v41; // rcx
  _DWORD *v42; // rcx
  __int64 (__fastcall *v43)(__int64, __int64); // rax
  __int64 v44; // rdi
  __int64 (__fastcall *v45)(__int64, __int64); // rax
  _DWORD *v46; // r8
  _DWORD *v47; // r9
  __int64 v48; // rax
  __int64 v49; // rax
  _DWORD *v50; // rdx
  _QWORD *v52; // [rsp+38h] [rbp-A0h]
  __int64 v53; // [rsp+40h] [rbp-98h] BYREF
  __int64 v54; // [rsp+48h] [rbp-90h]
  _DWORD *v55; // [rsp+50h] [rbp-88h]
  __int64 v56; // [rsp+58h] [rbp-80h]
  char v57[8]; // [rsp+60h] [rbp-78h] BYREF
  __int64 v58; // [rsp+68h] [rbp-70h]
  _QWORD *v59; // [rsp+78h] [rbp-60h]
  __int64 v60; // [rsp+80h] [rbp-58h] BYREF
  _DWORD *v61; // [rsp+88h] [rbp-50h]
  _DWORD *v62; // [rsp+90h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v57, 0, 56);
  v58 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v59 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v57, args, 2, &v60) )
    return 0;
  v52 = v4;
  v6 = v59;
  (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180011940 + 8))(&v53, 0, 24);
  v53 = 0;
  v7 = (*(__int64 (__fastcall **)(_QWORD))(qword_180011940 + 344))(0);
  if ( !v7 )
    goto LABEL_73;
  v8 = v7;
  v9 = v61;
  if ( !v61 )
    goto LABEL_50;
  ++*v61;
  v54 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v9);
  v10 = (*v9)-- == 1;
  if ( !v10 )
  {
    if ( v54 )
      goto LABEL_8;
LABEL_50:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v8 = 0;
    v30 = v4;
    v31 = v54;
    if ( !v54 )
      goto LABEL_63;
    goto LABEL_53;
  }
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9);
  if ( !v54 )
    goto LABEL_50;
LABEL_8:
  v11 = (*(__int64 (**)(void))(qword_180011940 + 112))();
  if ( !v11 )
  {
LABEL_56:
    if ( !(*(__int64 (**)(void))(qword_180011940 + 296))() )
      goto LABEL_62;
LABEL_57:
    v10 = (*(_DWORD *)v8)-- == 1;
    v30 = v52;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v8 = 0;
    v31 = v54;
    if ( v54 )
      goto LABEL_53;
LABEL_63:
    v32 = v55;
    if ( !v55 )
      goto LABEL_65;
    goto LABEL_64;
  }
  v56 = v8;
  v12 = v55;
  v55 = (_DWORD *)v11;
  if ( v12 )
    goto LABEL_14;
  while ( 1 )
  {
    v14 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v15 = v6[3];
    if ( v15 )
    {
      ++*(_DWORD *)v15;
      v16 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v57, v15, 1);
      v10 = (*(_DWORD *)v15)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v15 + 8) + 48LL))(v15);
    }
    else
    {
      v16 = 0;
    }
    v17 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_180011940 + 40);
    v18 = v55;
    if ( v55 )
      ++*v55;
    v19 = v6[4];
    if ( v19 )
    {
      ++*(_DWORD *)v19;
      v20 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v57, v19, 1);
      v10 = (*(_DWORD *)v19)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v19 + 8) + 48LL))(v19);
    }
    else
    {
      v20 = 0;
    }
    v21 = v17(1, 2, v18, v20);
    v22 = v14(0, v16, 1, 0, v21, 0);
    if ( !v22 )
      break;
    v23 = v22;
    v24 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v22);
    v10 = (*(_DWORD *)v23)-- == 1;
    if ( v10 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v23 + 8) + 48LL))(v23);
      if ( !v24 )
        goto LABEL_12;
    }
    else if ( !v24 )
    {
      goto LABEL_12;
    }
    if ( v24 == -1 )
      goto LABEL_62;
    v25 = v55;
    if ( v55 )
      ++*v55;
    v26 = v6[5];
    if ( v26 )
    {
      v27 = *(_DWORD *)v26 + 1;
      *(_DWORD *)v26 = v27;
      if ( !v25 )
      {
        v28 = 0;
        *(_DWORD *)v26 = v27 - 1;
        if ( v27 == 1 )
          goto LABEL_38;
        goto LABEL_39;
      }
      v28 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v25, v26);
      v10 = (*v25)-- == 1;
      if ( v10 )
LABEL_35:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v25 + 1) + 48LL))(v25);
    }
    else
    {
      if ( !v25 )
        goto LABEL_73;
      v28 = 0;
      v10 = (*v25)-- == 1;
      if ( v10 )
        goto LABEL_35;
    }
    if ( v26 )
    {
      v10 = (*(_DWORD *)v26)-- == 1;
      if ( v10 )
LABEL_38:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
    }
LABEL_39:
    if ( !v28 )
      goto LABEL_73;
    v29 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 336))(v8, v28);
    v10 = (*(_DWORD *)v28)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
    if ( v29 == -1 )
      goto LABEL_57;
LABEL_12:
    v13 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v54);
    if ( !v13 )
      goto LABEL_56;
    v12 = v55;
    v55 = (_DWORD *)v13;
    if ( v12 )
    {
LABEL_14:
      v10 = (*v12)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v12 + 1) + 48LL))();
    }
  }
  v8 = v56;
LABEL_62:
  v30 = v52;
  v31 = v54;
  if ( !v54 )
    goto LABEL_63;
LABEL_53:
  v10 = (*(_DWORD *)v31)-- == 1;
  if ( !v10 )
    goto LABEL_63;
  (*(void (**)(void))(*(_QWORD *)(v31 + 8) + 48LL))();
  v32 = v55;
  if ( v55 )
  {
LABEL_64:
    v10 = (*v32)-- == 1;
    if ( !v10 )
      goto LABEL_65;
    (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
    if ( !v8 )
      goto LABEL_73;
LABEL_66:
    v33 = v62;
    v62 = (_DWORD *)v8;
    if ( v33 )
    {
      v10 = (*v33)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v33 + 1) + 48LL))();
    }
    v34 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64))(qword_180011940 + 32);
    v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180011940 + 48);
    v36 = v30[6];
    if ( v36 )
    {
      ++*(_DWORD *)v36;
      v37 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v57, v36, 1);
      v10 = (*(_DWORD *)v36)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
    }
    else
    {
      v37 = 0;
    }
    v43 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v62 )
      ++*v62;
    v44 = v43(1, 1);
    v45 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    v46 = (_DWORD *)v30[7];
    if ( v46 )
      ++*v46;
    v47 = (_DWORD *)v30[8];
    if ( v47 )
      ++*v47;
    v48 = v45(3, 1);
    v49 = v35(0, v37, 1, 1, v44, v48);
    v50 = (_DWORD *)v30[9];
    if ( v50 )
      ++*v50;
    v39 = (_DWORD *)v34(v49, v50, 7);
    v38 = 2 - (v39 == 0);
    v40 = v60;
    if ( !v60 )
      goto LABEL_89;
LABEL_74:
    v10 = (*(_DWORD *)v40)-- == 1;
    if ( !v10 )
      goto LABEL_89;
    (*(void (**)(void))(*(_QWORD *)(v40 + 8) + 48LL))();
    v41 = v61;
    if ( v61 )
      goto LABEL_76;
LABEL_90:
    v42 = v62;
    if ( v62 )
      goto LABEL_91;
LABEL_92:
    if ( v38 == 1 )
      goto LABEL_93;
LABEL_97:
    if ( !v39 )
    {
      v39 = *(_DWORD **)(qword_180011940 + 224);
      if ( !v39 )
        return 0;
      ++*v39;
    }
    return v39;
  }
LABEL_65:
  if ( v8 )
    goto LABEL_66;
LABEL_73:
  v38 = 1;
  v39 = 0;
  v40 = v60;
  if ( v60 )
    goto LABEL_74;
LABEL_89:
  v41 = v61;
  if ( !v61 )
    goto LABEL_90;
LABEL_76:
  v10 = (*v41)-- == 1;
  if ( !v10 )
    goto LABEL_90;
  (*(void (**)(void))(*((_QWORD *)v41 + 1) + 48LL))();
  v42 = v62;
  if ( !v62 )
    goto LABEL_92;
LABEL_91:
  v10 = (*v42)-- == 1;
  if ( !v10 )
    goto LABEL_92;
  (*(void (**)(void))(*((_QWORD *)v42 + 1) + 48LL))();
  if ( v38 != 1 )
    goto LABEL_97;
LABEL_93:
  (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
  return 0;
}


// 0x180008a90 CardMasterMergeLogic__select_merge_cells

void *__fastcall CardMasterMergeLogic__select_merge_cells(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v7; // rsi
  __int64 v8; // rdi
  bool v9; // zf
  __int64 (__fastcall *v10)(__int64, __int64); // rax
  int v11; // ebx
  __int64 v12; // rax
  _DWORD *v13; // rsi
  __int64 v14; // rax
  _DWORD *v15; // rcx
  __int64 (__fastcall *v16)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v17; // rbx
  __int64 v18; // rsi
  __int64 v19; // rdi
  __int64 (__fastcall *v20)(__int64, __int64); // rax
  __int64 v21; // rax
  __int64 v22; // rax
  _DWORD *v23; // rcx
  __int64 (__fastcall *v24)(_BYTE *, __int64); // rax
  _DWORD *v25; // r9
  __int64 v26; // rax
  __int64 v27; // rsi
  int v28; // edi
  __int64 (__fastcall *v29)(_BYTE *, __int64); // rax
  _DWORD *v30; // r9
  __int64 v31; // rax
  __int64 v32; // rsi
  int v33; // edi
  __int64 (__fastcall *v34)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v35; // rsi
  __int64 v36; // rbx
  __int64 v37; // r14
  _DWORD *v38; // rcx
  _DWORD *v39; // rcx
  _DWORD *v40; // rcx
  _DWORD *v41; // rcx
  _DWORD *v42; // rcx
  _DWORD *v43; // rcx
  __int64 (__fastcall *v45)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v46; // rdi
  __int64 v47; // rsi
  __int64 v48; // r14
  __int64 (__fastcall *v49)(__int64, __int64, _DWORD *, _DWORD *, __int64, _DWORD *); // rbp
  _DWORD *v50; // r12
  _DWORD *v51; // rbx
  _DWORD *v52; // rdi
  __int64 v53; // rsi
  __int64 v54; // r15
  _DWORD *v55; // rax
  __int64 v56; // rax
  __int64 v57; // rax
  __int64 (__fastcall *v58)(__int64, __int64); // rax
  _DWORD *v59; // rdx
  __int64 v60; // rax
  _BYTE v61[8]; // [rsp+30h] [rbp-98h] BYREF
  __int64 v62; // [rsp+38h] [rbp-90h]
  _QWORD *v63; // [rsp+48h] [rbp-80h]
  _DWORD *v64; // [rsp+50h] [rbp-78h] BYREF
  _DWORD *v65; // [rsp+58h] [rbp-70h]
  _DWORD *v66; // [rsp+60h] [rbp-68h]
  _DWORD *v67; // [rsp+68h] [rbp-60h]
  _DWORD *v68; // [rsp+70h] [rbp-58h]
  _DWORD *v69; // [rsp+78h] [rbp-50h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v61, 0, 80);
  v62 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v63 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v61, args, 4, &v64) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v4[3];
  if ( v7 )
  {
    ++*(_DWORD *)v7;
    v8 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v61, v7, 1);
    v9 = (*(_DWORD *)v7)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v7 + 8) + 48LL))(v7);
  }
  else
  {
    v8 = 0;
  }
  v10 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v67 )
    ++*v67;
  v11 = 1;
  v12 = v10(1, 1);
  v13 = 0;
  v14 = v6(0, v8, 1, 0, v12, 0);
  if ( !v14 )
  {
LABEL_58:
    v38 = v64;
    if ( !v64 )
      goto LABEL_61;
    goto LABEL_59;
  }
  v15 = v68;
  v68 = (_DWORD *)v14;
  if ( v15 )
  {
    v9 = (*v15)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
  }
  v16 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v17 = v64;
  if ( v64 )
    ++*v64;
  v18 = v4[4];
  if ( !v18 )
  {
    v19 = 0;
    if ( !v17 )
      goto LABEL_25;
    v9 = (*v17)-- == 1;
    if ( v9 )
      goto LABEL_19;
LABEL_23:
    if ( !v18 )
      goto LABEL_25;
LABEL_24:
    v9 = (*(_DWORD *)v18)-- == 1;
    if ( !v9 )
      goto LABEL_25;
LABEL_56:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v18 + 8) + 48LL))(v18);
    goto LABEL_25;
  }
  ++*(_DWORD *)v18;
  if ( !v17 )
  {
    v19 = 0;
    v9 = (*(_DWORD *)v18)-- == 1;
    if ( !v9 )
      goto LABEL_25;
    goto LABEL_56;
  }
  v19 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v17, v18);
  v9 = (*v17)-- == 1;
  if ( !v9 )
    goto LABEL_23;
LABEL_19:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
  if ( v18 )
    goto LABEL_24;
LABEL_25:
  v20 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v66 )
    ++*v66;
  v11 = 1;
  v21 = v20(1, 1);
  v13 = 0;
  v22 = v16(0, v19, 1, 0, v21, 0);
  if ( !v22 )
    goto LABEL_58;
  v23 = v69;
  v69 = (_DWORD *)v22;
  if ( v23 )
  {
    v9 = (*v23)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v23 + 1) + 48LL))();
  }
  v24 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180011940 + 64);
  if ( v68 )
    ++*v68;
  v25 = (_DWORD *)v4[5];
  if ( v25 )
    ++*v25;
  v26 = v24(v61, 2);
  if ( !v26 )
  {
    v13 = 0;
    goto LABEL_58;
  }
  v27 = v26;
  v28 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v26);
  v9 = (*(_DWORD *)v27)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  if ( v28 == -1 )
    goto LABEL_84;
  if ( !v28 )
  {
    v29 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180011940 + 64);
    if ( v68 )
      ++*v68;
    v30 = (_DWORD *)v4[8];
    if ( v30 )
      ++*v30;
    v31 = v29(v61, 2);
    if ( v31 )
    {
      v32 = v31;
      v33 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v31);
      v9 = (*(_DWORD *)v32)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
      if ( v33 != -1 )
      {
        v34 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v35 = v64;
        if ( v64 )
          ++*v64;
        v36 = v4[9];
        if ( v36 )
        {
          ++*(_DWORD *)v36;
          if ( !v35 )
          {
            v37 = 0;
LABEL_126:
            v9 = (*(_DWORD *)v36)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
LABEL_128:
            v58 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            if ( v65 )
              ++*v65;
            if ( v66 )
              ++*v66;
            if ( v67 )
              ++*v67;
            if ( v33 )
            {
              v59 = (_DWORD *)v4[8];
              if ( !v59 )
              {
LABEL_137:
                v60 = v58(1, 4);
                v57 = v34(0, v37, 1, 0, v60, 0);
                goto LABEL_138;
              }
            }
            else
            {
              v59 = (_DWORD *)v4[10];
              if ( !v59 )
                goto LABEL_137;
            }
            ++*v59;
            goto LABEL_137;
          }
          v37 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v35, v36);
          v9 = (*v35)-- == 1;
          if ( v9 )
          {
LABEL_53:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v35 + 1) + 48LL))(v35);
            if ( !v36 )
              goto LABEL_128;
            goto LABEL_126;
          }
        }
        else
        {
          v37 = 0;
          if ( !v35 )
            goto LABEL_128;
          v9 = (*v35)-- == 1;
          if ( v9 )
            goto LABEL_53;
        }
        if ( !v36 )
          goto LABEL_128;
        goto LABEL_126;
      }
    }
LABEL_84:
    v13 = 0;
    v38 = v64;
    if ( !v64 )
      goto LABEL_61;
    goto LABEL_59;
  }
  v45 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v46 = v64;
  if ( v64 )
    ++*v64;
  v47 = v4[6];
  if ( !v47 )
  {
    v48 = 0;
    if ( !v46 )
      goto LABEL_100;
    v9 = (*v46)-- == 1;
    if ( v9 )
    {
LABEL_91:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v46 + 1) + 48LL))(v46);
      if ( !v47 )
        goto LABEL_100;
      goto LABEL_98;
    }
LABEL_95:
    if ( !v47 )
      goto LABEL_100;
    goto LABEL_98;
  }
  ++*(_DWORD *)v47;
  if ( v46 )
  {
    v48 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v46, v47);
    v9 = (*v46)-- == 1;
    if ( v9 )
      goto LABEL_91;
    goto LABEL_95;
  }
  v48 = 0;
LABEL_98:
  v9 = (*(_DWORD *)v47)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
LABEL_100:
  v49 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, __int64, _DWORD *))(qword_180011940 + 40);
  v50 = v65;
  if ( v65 )
    ++*v65;
  v51 = v66;
  if ( v66 )
    ++*v66;
  v52 = v67;
  if ( v67 )
    ++*v67;
  v53 = v4[7];
  if ( v53 )
  {
    ++*(_DWORD *)v53;
    if ( !v52 )
    {
      v54 = 0;
      goto LABEL_116;
    }
    v54 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v52, v53);
    v9 = (*v52)-- == 1;
    if ( v9 )
      goto LABEL_109;
    goto LABEL_113;
  }
  v54 = 0;
  if ( v52 )
  {
    v9 = (*v52)-- == 1;
    if ( v9 )
    {
LABEL_109:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v52 + 1) + 48LL))(v52);
      if ( !v53 )
        goto LABEL_118;
LABEL_116:
      v9 = (*(_DWORD *)v53)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v53 + 8) + 48LL))(v53);
      goto LABEL_118;
    }
LABEL_113:
    if ( !v53 )
      goto LABEL_118;
    goto LABEL_116;
  }
LABEL_118:
  v55 = v69;
  if ( v69 )
    ++*v69;
  v56 = v49(1, 4, v50, v51, v54, v55);
  v57 = v45(0, v48, 1, 0, v56, 0);
LABEL_138:
  v13 = (_DWORD *)v57;
  v11 = 2 - (v57 == 0);
  v38 = v64;
  if ( !v64 )
    goto LABEL_61;
LABEL_59:
  v9 = (*v38)-- == 1;
  if ( v9 )
    (*(void (**)(void))(*((_QWORD *)v38 + 1) + 48LL))();
LABEL_61:
  v39 = v65;
  if ( v65 )
  {
    v9 = (*v65)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v39 + 1) + 48LL))();
  }
  v40 = v66;
  if ( v66 )
  {
    v9 = (*v66)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v40 + 1) + 48LL))();
  }
  v41 = v67;
  if ( v67 )
  {
    v9 = (*v67)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v41 + 1) + 48LL))();
  }
  v42 = v68;
  if ( v68 && (v9 = *v68 == 1, --*v68, v9) )
  {
    (*(void (**)(void))(*((_QWORD *)v42 + 1) + 48LL))();
    v43 = v69;
    if ( !v69 )
      goto LABEL_74;
  }
  else
  {
    v43 = v69;
    if ( !v69 )
      goto LABEL_74;
  }
  v9 = (*v43)-- == 1;
  if ( v9 )
  {
    (*(void (**)(void))(*((_QWORD *)v43 + 1) + 48LL))();
    if ( v11 == 1 )
      goto LABEL_75;
    goto LABEL_81;
  }
LABEL_74:
  if ( v11 == 1 )
  {
LABEL_75:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_81:
  if ( v13 )
    return v13;
  v13 = *(_DWORD **)(qword_180011940 + 224);
  if ( v13 )
  {
    ++*v13;
    return v13;
  }
  return 0;
}


// 0x180009130 CardMasterMergeLogic__select_for_many_neighbors

void *__fastcall CardMasterMergeLogic__select_for_many_neighbors(void *frame, void *args)
{
  _QWORD *v4; // r13
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  __int64 v6; // rsi
  bool v7; // zf
  _QWORD *v8; // r15
  __int64 v9; // rax
  __int64 v10; // r14
  _DWORD *v11; // rsi
  __int64 v12; // rax
  int v13; // ebp
  _DWORD *v14; // rsi
  _DWORD *v15; // rcx
  _DWORD *v16; // rcx
  _DWORD *v17; // rcx
  __int64 (__fastcall *v18)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v19; // rsi
  __int64 v20; // rbx
  int v21; // eax
  __int64 v22; // rdi
  __int64 (__fastcall *v23)(__int64, __int64); // rax
  __int64 v24; // rax
  __int64 v25; // rax
  __int64 v26; // rsi
  int v27; // edi
  __int64 v28; // rsi
  int v29; // edi
  _DWORD *v30; // rsi
  int v31; // edi
  _DWORD *v32; // rcx
  _DWORD *v33; // rcx
  _DWORD *v34; // rcx
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v36; // rsi
  __int64 v37; // rdi
  __int64 v38; // rcx
  __int64 (__fastcall *v39)(__int64, __int64); // rax
  __int64 v40; // rax
  _DWORD *v41; // rax
  _DWORD *v42; // rcx
  __int64 (__fastcall *v43)(char *, __int64, _DWORD *); // rbx
  _DWORD *v44; // r9
  __int64 v45; // rax
  __int64 v46; // rsi
  int v47; // edi
  __int64 (__fastcall *v48)(char *, __int64); // rax
  _DWORD *v49; // r9
  __int64 v50; // rax
  __int64 v51; // rsi
  int v52; // edi
  __int64 (__fastcall *v53)(char *, __int64); // rax
  _DWORD *v54; // r9
  __int64 v55; // rax
  __int64 v56; // rsi
  int v57; // edi
  __int64 (__fastcall *v58)(char *, __int64); // rax
  _DWORD *v59; // r9
  __int64 v60; // rax
  __int64 v61; // rsi
  int v62; // eax
  __int64 (__fastcall *v63)(char *, __int64); // rax
  _DWORD *v64; // r9
  __int64 v65; // rax
  int v66; // edi
  __int64 (__fastcall *v67)(__int64, __int64, __int64); // r14
  _DWORD *v68; // rbx
  __int64 v69; // rdi
  __int64 v70; // rsi
  __int64 v71; // rax
  __int64 (__fastcall *v72)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v73; // rdi
  __int64 v74; // rsi
  __int64 (__fastcall *v75)(__int64, __int64, _DWORD *, __int64, __int64); // r14
  _DWORD *v76; // r12
  _DWORD *v77; // rbx
  __int64 v78; // rdi
  __int64 v79; // r15
  _DWORD *v80; // rsi
  __int64 v81; // rdi
  __int64 (__fastcall *v82)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v83; // rbx
  __int64 v84; // rax
  _DWORD *v85; // rax
  _DWORD *v86; // rcx
  __int64 (__fastcall *v87)(__int64, __int64, _DWORD *); // rbx
  _DWORD *v88; // r9
  __int64 (__fastcall *v89)(__int64, __int64, __int64, __int64, __int64); // r12
  _DWORD *v90; // rsi
  __int64 v91; // rdi
  __int64 v92; // r14
  _DWORD *v93; // rsi
  __int64 v94; // rbx
  __int64 v95; // r15
  _DWORD *v96; // rdi
  __int64 v97; // rbx
  __int64 v98; // rsi
  __int64 v99; // rax
  _DWORD *v100; // rcx
  _DWORD *v101; // rcx
  _DWORD *v102; // rcx
  __int64 (__fastcall *v103)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v104; // rbx
  __int64 v105; // rsi
  __int64 v106; // rdi
  __int64 (__fastcall *v107)(__int64, __int64); // rax
  _DWORD *v108; // rcx
  __int64 v109; // rax
  __int64 v110; // rax
  _DWORD *v111; // rcx
  __int64 (__fastcall *v112)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v113; // rbx
  __int64 v114; // rsi
  __int64 v115; // rdi
  __int64 (__fastcall *v116)(__int64, __int64); // rax
  _DWORD *v117; // rcx
  __int64 v118; // rax
  __int64 v119; // rax
  _DWORD *v120; // rcx
  __int64 (__fastcall *v121)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v122; // rbx
  __int64 v123; // rsi
  __int64 v124; // rdi
  __int64 (__fastcall *v125)(__int64, __int64); // rax
  _DWORD *v126; // rcx
  __int64 v127; // rax
  __int64 v128; // rax
  _DWORD *v129; // rcx
  __int64 v130; // rsi
  __int64 v131; // r14
  __int64 (__fastcall *v132)(__int64, __int64, __int64, __int64); // r12
  __int64 (__fastcall *v133)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v134; // rdi
  __int64 v135; // rsi
  __int64 (__fastcall *v136)(__int64, __int64); // rax
  __int64 v137; // rax
  __int64 v138; // rdi
  __int64 v139; // rbx
  __int64 (__fastcall *v140)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v141; // rsi
  __int64 (__fastcall *v142)(__int64, __int64); // rax
  __int64 v143; // rax
  __int64 v144; // rax
  __int64 v145; // rax
  __int64 v146; // rax
  _DWORD *v147; // rcx
  __int64 v148; // rsi
  __int64 v149; // r14
  __int64 (__fastcall *v150)(__int64, __int64, __int64, __int64); // r12
  __int64 (__fastcall *v151)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v152; // rdi
  __int64 v153; // rsi
  __int64 (__fastcall *v154)(__int64, __int64); // rax
  __int64 v155; // rax
  __int64 v156; // rdi
  __int64 v157; // rbx
  __int64 (__fastcall *v158)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v159; // rsi
  __int64 (__fastcall *v160)(__int64, __int64); // rax
  __int64 v161; // rax
  __int64 v162; // rax
  __int64 v163; // rax
  __int64 v164; // rax
  _DWORD *v165; // rdi
  _DWORD *v166; // rcx
  __int64 (__fastcall *v167)(char *, __int64, _DWORD *, __int64); // r14
  __int64 (__fastcall *v168)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v169; // rsi
  __int64 v170; // rbx
  __int64 (__fastcall *v171)(__int64, __int64); // rax
  __int64 v172; // rax
  __int64 v173; // rax
  __int64 v174; // rax
  __int64 v175; // rdi
  int v176; // esi
  __int64 v177; // rax
  __int64 (__fastcall *v178)(char *, __int64, _DWORD *, __int64); // r14
  _DWORD *v179; // rdi
  __int64 (__fastcall *v180)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v181; // rsi
  __int64 v182; // rbx
  __int64 (__fastcall *v183)(__int64, __int64); // rax
  _DWORD *v184; // r8
  __int64 (__fastcall *v185)(__int64, __int64); // rax
  __int64 v186; // rax
  __int64 v187; // rax
  __int64 v188; // rax
  __int64 v189; // rdi
  int v190; // esi
  _DWORD *v191; // rcx
  _DWORD *v192; // rcx
  _DWORD *v193; // rcx
  _DWORD *v194; // rcx
  _DWORD *v195; // rcx
  _DWORD *v196; // rcx
  _DWORD *v197; // rcx
  _DWORD *v198; // rcx
  _DWORD *v199; // rcx
  _DWORD *v200; // rcx
  _DWORD *v201; // rcx
  _DWORD *v202; // rcx
  __int64 v204; // [rsp+38h] [rbp-100h]
  unsigned int (__fastcall *v205)(char *, __int64, __int64, _DWORD **); // [rsp+38h] [rbp-100h]
  __int64 (__fastcall *v206)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-100h]
  __int64 (__fastcall *v207)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-100h]
  char v208[8]; // [rsp+40h] [rbp-F8h] BYREF
  __int64 v209; // [rsp+48h] [rbp-F0h]
  _QWORD *v210; // [rsp+58h] [rbp-E0h]
  __int64 v211; // [rsp+60h] [rbp-D8h] BYREF
  _DWORD *v212; // [rsp+68h] [rbp-D0h]
  _DWORD *v213; // [rsp+70h] [rbp-C8h]
  _DWORD *v214; // [rsp+78h] [rbp-C0h]
  _DWORD *v215; // [rsp+80h] [rbp-B8h]
  _DWORD *v216; // [rsp+88h] [rbp-B0h]
  _DWORD *v217; // [rsp+90h] [rbp-A8h]
  _DWORD *v218; // [rsp+98h] [rbp-A0h]
  _DWORD *v219; // [rsp+A0h] [rbp-98h]
  _DWORD *v220; // [rsp+A8h] [rbp-90h]
  _DWORD *v221; // [rsp+B0h] [rbp-88h]
  _DWORD *v222; // [rsp+B8h] [rbp-80h]
  _DWORD *v223; // [rsp+C0h] [rbp-78h]
  _DWORD *v224; // [rsp+C8h] [rbp-70h]
  _DWORD *v225; // [rsp+D0h] [rbp-68h]
  _DWORD *v226; // [rsp+E0h] [rbp-58h] BYREF
  _DWORD *v227; // [rsp+E8h] [rbp-50h]
  _DWORD *v228; // [rsp+F0h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v208, 0, 152);
  v209 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v210 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v208, args, 5, &v211) )
    return 0;
  v6 = v211;
  v211 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 272))(v211);
  if ( !v211 )
  {
    v13 = 1;
    v14 = 0;
    v15 = v212;
    if ( !v212 )
      goto LABEL_415;
    goto LABEL_16;
  }
  if ( v6 )
  {
    v7 = (*(_DWORD *)v6)-- == 1;
    if ( v7 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6);
  }
  v8 = v210;
  (*(void (__fastcall **)(_DWORD **, _QWORD, __int64))(qword_180011940 + 8))(&v226, 0, 24);
  v226 = 0;
  v9 = (*(__int64 (__fastcall **)(_QWORD))(qword_180011940 + 344))(0);
  if ( !v9 )
    goto LABEL_72;
  v10 = v9;
  v11 = v214;
  if ( v214 )
  {
    ++*v214;
    v227 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v11);
    v7 = (*v11)-- == 1;
    if ( v7 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v11 + 1) + 48LL))(v11);
    if ( v227 )
    {
      v12 = (*(__int64 (**)(void))(qword_180011940 + 112))();
      if ( !v12 )
      {
LABEL_55:
        if ( !(*(__int64 (**)(void))(qword_180011940 + 296))() )
          goto LABEL_59;
        goto LABEL_56;
      }
      while ( 1 )
      {
        v17 = v228;
        v228 = (_DWORD *)v12;
        if ( v17 )
        {
          v7 = (*v17)-- == 1;
          if ( v7 )
            (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
        }
        v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        if ( v211 )
        {
          v19 = (*(__int64 (**)(void))(qword_180011940 + 264))();
          v20 = v8[3];
          if ( !v20 )
            goto LABEL_31;
        }
        else
        {
          v19 = 0;
          v20 = v8[3];
          if ( !v20 )
          {
LABEL_31:
            v22 = 0;
            if ( !v19 )
              goto LABEL_36;
            v7 = (*(_DWORD *)v19)-- == 1;
            if ( !v7 )
            {
LABEL_33:
              if ( !v20 )
                goto LABEL_36;
LABEL_34:
              v7 = (*(_DWORD *)v20)-- == 1;
              if ( !v7 )
                goto LABEL_36;
LABEL_35:
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
              goto LABEL_36;
            }
            goto LABEL_28;
          }
        }
        v21 = *(_DWORD *)v20 + 1;
        *(_DWORD *)v20 = v21;
        if ( v19 )
        {
          v22 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v19, v20);
          v7 = (*(_DWORD *)v19)-- == 1;
          if ( !v7 )
            goto LABEL_33;
LABEL_28:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v19 + 8) + 48LL))(v19);
          if ( v20 )
            goto LABEL_34;
          goto LABEL_36;
        }
        v22 = 0;
        *(_DWORD *)v20 = v21 - 1;
        if ( v21 == 1 )
          goto LABEL_35;
LABEL_36:
        v23 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        if ( v228 )
          ++*v228;
        v24 = v23(1, 1);
        v25 = v18(0, v22, 1, 0, v24, 0);
        if ( !v25 )
          goto LABEL_59;
        v26 = v25;
        v27 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v25);
        v7 = (*(_DWORD *)v26)-- == 1;
        if ( v7 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
        if ( v27 < 0 )
          goto LABEL_59;
        if ( v27 )
        {
          v28 = *(_QWORD *)(qword_180011940 + 240);
          if ( !v28 )
            goto LABEL_59;
        }
        else
        {
          v28 = *(_QWORD *)(qword_180011940 + 232);
          if ( !v28 )
            goto LABEL_59;
        }
        ++*(_DWORD *)v28;
        v29 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
        v7 = (*(_DWORD *)v28)-- == 1;
        if ( v7 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
        if ( v29 )
        {
          if ( v29 == -1 )
            goto LABEL_59;
          v30 = v228;
          if ( !v228 )
            goto LABEL_72;
          ++*v228;
          v31 = (*(__int64 (__fastcall **)(__int64, _DWORD *))(qword_180011940 + 336))(v10, v30);
          v7 = (*v30)-- == 1;
          if ( v7 )
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v30 + 1) + 48LL))(v30);
          if ( v31 == -1 )
            break;
        }
        v12 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v227);
        if ( !v12 )
          goto LABEL_55;
      }
    }
  }
LABEL_56:
  v7 = (*(_DWORD *)v10)-- == 1;
  if ( v7 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
  v10 = 0;
LABEL_59:
  v32 = v227;
  if ( v227 )
  {
    v7 = (*v227)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
  }
  v33 = v228;
  if ( v228 )
  {
    v7 = (*v228)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v33 + 1) + 48LL))();
  }
  if ( !v10 )
  {
LABEL_72:
    v13 = 1;
    v14 = 0;
    goto LABEL_73;
  }
  v34 = v216;
  v216 = (_DWORD *)v10;
  if ( v34 )
  {
    v7 = (*v34)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
  }
  v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v36 = v4[4];
  if ( v36 )
  {
    ++*(_DWORD *)v36;
    v37 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v208, v36, 1);
    v7 = (*(_DWORD *)v36)-- == 1;
    if ( v7 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  }
  else
  {
    v37 = 0;
  }
  v39 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v216 )
    ++*v216;
  v13 = 1;
  v40 = v39(1, 1);
  v14 = 0;
  v41 = (_DWORD *)v35(0, v37, 1, 0, v40, 0);
  if ( !v41 )
    goto LABEL_73;
  v42 = v217;
  v217 = v41;
  if ( v42 )
  {
    v7 = (*v42)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v42 + 1) + 48LL))();
    v41 = v217;
    v43 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180011940 + 64);
    if ( !v217 )
    {
      v41 = 0;
      v44 = (_DWORD *)v4[5];
      if ( !v44 )
        goto LABEL_90;
      goto LABEL_89;
    }
  }
  else
  {
    v43 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180011940 + 64);
  }
  ++*v41;
  v44 = (_DWORD *)v4[5];
  if ( v44 )
LABEL_89:
    ++*v44;
LABEL_90:
  v45 = v43(v208, 2, v41);
  if ( !v45 )
    goto LABEL_413;
  v46 = v45;
  v47 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v45);
  v7 = (*(_DWORD *)v46)-- == 1;
  if ( v7 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
  if ( v47 == -1 )
    goto LABEL_413;
  if ( v47 )
  {
    v67 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
    v68 = v214;
    if ( v214 )
      ++*v214;
    v69 = v4[5];
    if ( v69 )
    {
      ++*(_DWORD *)v69;
      if ( !v68 )
        goto LABEL_147;
      goto LABEL_140;
    }
LABEL_149:
    v70 = 0;
    if ( !v68 )
      goto LABEL_154;
    v7 = (*v68)-- == 1;
    if ( v7 )
      goto LABEL_141;
    goto LABEL_151;
  }
  v48 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
  if ( v217 )
    ++*v217;
  v49 = (_DWORD *)v4[6];
  if ( v49 )
    ++*v49;
  v50 = v48(v208, 2);
  if ( !v50 )
    goto LABEL_413;
  v51 = v50;
  v52 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v50);
  v7 = (*(_DWORD *)v51)-- == 1;
  if ( v7 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v51 + 8) + 48LL))(v51);
  if ( v52 == -1 )
    goto LABEL_413;
  if ( v52 )
  {
    v67 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
    v68 = v216;
    if ( v216 )
      ++*v216;
    v69 = v4[5];
    if ( v69 )
    {
      ++*(_DWORD *)v69;
      if ( !v68 )
      {
LABEL_147:
        v70 = 0;
        v7 = (*(_DWORD *)v69)-- == 1;
        if ( v7 )
          goto LABEL_153;
        goto LABEL_154;
      }
LABEL_140:
      v70 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v68, v69);
      v7 = (*v68)-- == 1;
      if ( v7 )
      {
LABEL_141:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v68 + 1) + 48LL))(v68);
        if ( !v69 )
          goto LABEL_154;
LABEL_152:
        v7 = (*(_DWORD *)v69)-- == 1;
        if ( v7 )
LABEL_153:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v69 + 8) + 48LL))(v69);
LABEL_154:
        if ( v213 )
          ++*v213;
        v71 = v67(1, 2, v70);
LABEL_157:
        v14 = (_DWORD *)v71;
        v13 = 2 - (v71 == 0);
        v38 = v211;
        if ( !v211 )
          goto LABEL_414;
        goto LABEL_74;
      }
LABEL_151:
      if ( !v69 )
        goto LABEL_154;
      goto LABEL_152;
    }
    goto LABEL_149;
  }
  v53 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
  if ( v217 )
    ++*v217;
  v54 = (_DWORD *)v4[7];
  if ( v54 )
    ++*v54;
  v55 = v53(v208, 2);
  if ( !v55 )
    goto LABEL_413;
  v56 = v55;
  v57 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v55);
  v7 = (*(_DWORD *)v56)-- == 1;
  if ( v7 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v56 + 8) + 48LL))(v56);
  if ( v57 == -1 )
    goto LABEL_413;
  if ( v57 )
  {
    v72 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    if ( v211 )
    {
      v73 = (*(__int64 (**)(void))(qword_180011940 + 264))();
      v74 = v4[8];
      if ( v74 )
        goto LABEL_161;
    }
    else
    {
      v73 = 0;
      v74 = v4[8];
      if ( v74 )
      {
LABEL_161:
        ++*(_DWORD *)v74;
        if ( !v73 )
        {
          v204 = 0;
LABEL_171:
          v7 = (*(_DWORD *)v74)-- == 1;
          if ( v7 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v74 + 8) + 48LL))(v74);
LABEL_173:
          v75 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, __int64))(qword_180011940 + 40);
          v76 = v212;
          if ( v212 )
            ++*v212;
          v77 = v216;
          if ( v216 )
            ++*v216;
          v78 = v4[5];
          if ( v78 )
          {
            ++*(_DWORD *)v78;
            if ( !v77 )
            {
              v79 = 0;
LABEL_187:
              v7 = (*(_DWORD *)v78)-- == 1;
              if ( v7 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v78 + 8) + 48LL))(v78);
LABEL_189:
              v80 = v216;
              if ( v216 )
                ++*v216;
              v81 = v4[6];
              if ( v81 )
              {
                ++*(_DWORD *)v81;
                v82 = v72;
                if ( !v80 )
                {
                  v83 = 0;
LABEL_201:
                  v7 = (*(_DWORD *)v81)-- == 1;
                  if ( v7 )
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v81 + 8) + 48LL))(v81);
LABEL_203:
                  v13 = 1;
                  v84 = v75(1, 3, v76, v79, v83);
                  v14 = 0;
                  v85 = (_DWORD *)v82(0, v204, 1, 0, v84, 0);
                  if ( !v85 )
                    goto LABEL_73;
                  v86 = v218;
                  v218 = v85;
                  if ( v86 )
                  {
                    v7 = (*v86)-- == 1;
                    if ( v7 )
                      (*(void (**)(void))(*((_QWORD *)v86 + 1) + 48LL))();
                    v85 = v218;
                    v87 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
                    if ( !v218 )
                    {
                      v85 = 0;
                      v88 = v213;
                      if ( !v213 )
                        goto LABEL_213;
                      goto LABEL_212;
                    }
                  }
                  else
                  {
                    v87 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
                  }
                  ++*v85;
                  v88 = v213;
                  if ( !v213 )
                  {
LABEL_213:
                    v71 = v87(1, 2, v85);
                    goto LABEL_157;
                  }
LABEL_212:
                  ++*v88;
                  goto LABEL_213;
                }
                v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v80, v81);
                v7 = (*v80)-- == 1;
                if ( v7 )
                {
LABEL_194:
                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v80 + 1) + 48LL))(v80);
                  if ( !v81 )
                    goto LABEL_203;
                  goto LABEL_201;
                }
              }
              else
              {
                v82 = v72;
                v83 = 0;
                if ( !v80 )
                  goto LABEL_203;
                v7 = (*v80)-- == 1;
                if ( v7 )
                  goto LABEL_194;
              }
              if ( !v81 )
                goto LABEL_203;
              goto LABEL_201;
            }
            v79 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v77, v78);
            v7 = (*v77)-- == 1;
            if ( v7 )
            {
LABEL_180:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v77 + 1) + 48LL))(v77);
              if ( !v78 )
                goto LABEL_189;
              goto LABEL_187;
            }
          }
          else
          {
            v79 = 0;
            if ( !v77 )
              goto LABEL_189;
            v7 = (*v77)-- == 1;
            if ( v7 )
              goto LABEL_180;
          }
          if ( !v78 )
            goto LABEL_189;
          goto LABEL_187;
        }
        v204 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v73, v74);
        v7 = (*(_DWORD *)v73)-- == 1;
        if ( v7 )
        {
LABEL_163:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v73 + 8) + 48LL))(v73);
          if ( !v74 )
            goto LABEL_173;
          goto LABEL_171;
        }
LABEL_168:
        if ( !v74 )
          goto LABEL_173;
        goto LABEL_171;
      }
    }
    v204 = 0;
    if ( !v73 )
      goto LABEL_173;
    v7 = (*(_DWORD *)v73)-- == 1;
    if ( v7 )
      goto LABEL_163;
    goto LABEL_168;
  }
  v58 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
  if ( v215 )
    ++*v215;
  v59 = (_DWORD *)v4[9];
  if ( v59 )
    ++*v59;
  v60 = v58(v208, 5);
  if ( !v60 )
    goto LABEL_413;
  v61 = v60;
  v62 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v60);
  if ( v62 < 0 )
    goto LABEL_413;
  if ( v62 )
  {
    v7 = (*(_DWORD *)v61)-- == 1;
    if ( v7 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
    v63 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
    if ( v217 )
      ++*v217;
    v64 = (_DWORD *)v4[9];
    if ( v64 )
      ++*v64;
    v65 = v63(v208, 5);
    if ( !v65 )
      goto LABEL_413;
    v61 = v65;
    if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v65) < 0 )
      goto LABEL_413;
  }
  v66 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v61);
  v7 = (*(_DWORD *)v61)-- == 1;
  if ( v7 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
  if ( v66 == -1 )
    goto LABEL_413;
  if ( v66 )
  {
    v89 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_180011940 + 40);
    v205 = *(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(qword_180011940 + 152);
    v90 = v216;
    if ( v216 )
      ++*v216;
    v91 = v4[5];
    if ( v91 )
    {
      ++*(_DWORD *)v91;
      if ( !v90 )
      {
        v92 = 0;
LABEL_226:
        v7 = (*(_DWORD *)v91)-- == 1;
        if ( v7 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v91 + 8) + 48LL))(v91);
LABEL_228:
        v93 = v216;
        if ( v216 )
          ++*v216;
        v94 = v4[6];
        if ( v94 )
        {
          ++*(_DWORD *)v94;
          if ( !v93 )
          {
            v95 = 0;
LABEL_240:
            v7 = (*(_DWORD *)v94)-- == 1;
            if ( v7 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v94 + 8) + 48LL))(v94);
LABEL_242:
            v96 = v216;
            if ( v216 )
              ++*v216;
            v97 = v4[7];
            if ( v97 )
            {
              ++*(_DWORD *)v97;
              if ( !v96 )
              {
                v98 = 0;
LABEL_254:
                v7 = (*(_DWORD *)v97)-- == 1;
                if ( v7 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
LABEL_256:
                v13 = 1;
                v99 = v89(1, 3, v92, v95, v98);
                if ( v205(v208, v99, 3, &v226) == -1 || !v226 )
                  goto LABEL_413;
                v100 = v219;
                v219 = v226;
                if ( v100 )
                {
                  v7 = (*v100)-- == 1;
                  if ( v7 )
                    (*(void (**)(void))(*((_QWORD *)v100 + 1) + 48LL))();
                }
                if ( !v227 )
                  goto LABEL_413;
                v101 = v220;
                v220 = v227;
                if ( v101 )
                {
                  v7 = (*v101)-- == 1;
                  if ( v7 )
                    (*(void (**)(void))(*((_QWORD *)v101 + 1) + 48LL))();
                }
                if ( !v228 )
                  goto LABEL_413;
                v102 = v221;
                v221 = v228;
                if ( v102 )
                {
                  v7 = (*v102)-- == 1;
                  if ( v7 )
                    (*(void (**)(void))(*((_QWORD *)v102 + 1) + 48LL))();
                }
                v103 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                if ( v211 )
                {
                  v104 = (*(__int64 (**)(void))(qword_180011940 + 264))();
                  v105 = v4[10];
                  if ( v105 )
                    goto LABEL_271;
                }
                else
                {
                  v104 = 0;
                  v105 = v4[10];
                  if ( v105 )
                  {
LABEL_271:
                    ++*(_DWORD *)v105;
                    if ( !v104 )
                    {
                      v106 = 0;
LABEL_281:
                      v7 = (*(_DWORD *)v105)-- == 1;
                      if ( v7 )
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v105 + 8) + 48LL))(v105);
LABEL_283:
                      v107 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                      if ( v212 )
                        ++*v212;
                      if ( v219 )
                        ++*v219;
                      v108 = (_DWORD *)v4[11];
                      if ( v108 )
                        ++*v108;
                      v13 = 1;
                      v109 = v107(1, 3);
                      v14 = 0;
                      v110 = v103(0, v106, 1, 0, v109, 0);
                      if ( !v110 )
                        goto LABEL_73;
                      v111 = v222;
                      v222 = (_DWORD *)v110;
                      if ( v111 )
                      {
                        v7 = (*v111)-- == 1;
                        if ( v7 )
                          (*(void (**)(void))(*((_QWORD *)v111 + 1) + 48LL))();
                      }
                      v112 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                      if ( v211 )
                      {
                        v113 = (*(__int64 (**)(void))(qword_180011940 + 264))();
                        v114 = v4[10];
                        if ( v114 )
                          goto LABEL_295;
                      }
                      else
                      {
                        v113 = 0;
                        v114 = v4[10];
                        if ( v114 )
                        {
LABEL_295:
                          ++*(_DWORD *)v114;
                          if ( !v113 )
                          {
                            v115 = 0;
LABEL_305:
                            v7 = (*(_DWORD *)v114)-- == 1;
                            if ( v7 )
                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v114 + 8) + 48LL))(v114);
LABEL_307:
                            v116 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                            if ( v212 )
                              ++*v212;
                            if ( v220 )
                              ++*v220;
                            v117 = (_DWORD *)v4[11];
                            if ( v117 )
                              ++*v117;
                            v13 = 1;
                            v118 = v116(1, 3);
                            v14 = 0;
                            v119 = v112(0, v115, 1, 0, v118, 0);
                            if ( !v119 )
                              goto LABEL_73;
                            v120 = v223;
                            v223 = (_DWORD *)v119;
                            if ( v120 )
                            {
                              v7 = (*v120)-- == 1;
                              if ( v7 )
                                (*(void (**)(void))(*((_QWORD *)v120 + 1) + 48LL))();
                            }
                            v121 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                            if ( v211 )
                            {
                              v122 = (*(__int64 (**)(void))(qword_180011940 + 264))();
                              v123 = v4[10];
                              if ( v123 )
                                goto LABEL_319;
                            }
                            else
                            {
                              v122 = 0;
                              v123 = v4[10];
                              if ( v123 )
                              {
LABEL_319:
                                ++*(_DWORD *)v123;
                                if ( !v122 )
                                {
                                  v124 = 0;
LABEL_329:
                                  v7 = (*(_DWORD *)v123)-- == 1;
                                  if ( v7 )
                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v123 + 8) + 48LL))(v123);
LABEL_331:
                                  v125 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                  if ( v212 )
                                    ++*v212;
                                  if ( v221 )
                                    ++*v221;
                                  v126 = (_DWORD *)v4[11];
                                  if ( v126 )
                                    ++*v126;
                                  v13 = 1;
                                  v127 = v125(1, 3);
                                  v14 = 0;
                                  v128 = v121(0, v124, 1, 0, v127, 0);
                                  if ( !v128 )
                                    goto LABEL_73;
                                  v129 = v224;
                                  v224 = (_DWORD *)v128;
                                  if ( v129 )
                                  {
                                    v7 = (*v129)-- == 1;
                                    if ( v7 )
                                      (*(void (**)(void))(*((_QWORD *)v129 + 1) + 48LL))();
                                  }
                                  v206 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v130 = v4[12];
                                  if ( v130 )
                                  {
                                    ++*(_DWORD *)v130;
                                    v131 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v130,
                                             1);
                                    v7 = (*(_DWORD *)v130)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v130 + 8) + 48LL))(v130);
                                  }
                                  else
                                  {
                                    v131 = 0;
                                  }
                                  v132 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_180011940 + 40);
                                  v133 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v134 = v4[4];
                                  if ( v134 )
                                  {
                                    ++*(_DWORD *)v134;
                                    v135 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v134,
                                             1);
                                    v7 = (*(_DWORD *)v134)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v134 + 8) + 48LL))(v134);
                                  }
                                  else
                                  {
                                    v135 = 0;
                                  }
                                  v136 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                  if ( v222 )
                                    ++*v222;
                                  v137 = v136(1, 1);
                                  v138 = 0;
                                  v139 = v133(0, v135, 1, 0, v137, 0);
                                  v140 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v141 = v4[4];
                                  if ( v141 )
                                  {
                                    ++*(_DWORD *)v141;
                                    v138 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v141,
                                             1);
                                    v7 = (*(_DWORD *)v141)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v141 + 8) + 48LL))(v141);
                                  }
                                  v142 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                  if ( v223 )
                                    ++*v223;
                                  v13 = 1;
                                  v143 = v142(1, 1);
                                  v14 = 0;
                                  v144 = v140(0, v138, 1, 0, v143, 0);
                                  v145 = v132(1, 2, v139, v144);
                                  v146 = v206(0, v131, 1, 0, v145, 0);
                                  if ( !v146 )
                                    goto LABEL_73;
                                  v147 = v225;
                                  v225 = (_DWORD *)v146;
                                  if ( v147 )
                                  {
                                    v7 = (*v147)-- == 1;
                                    if ( v7 )
                                      (*(void (**)(void))(*((_QWORD *)v147 + 1) + 48LL))();
                                  }
                                  v207 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v148 = v4[12];
                                  if ( v148 )
                                  {
                                    ++*(_DWORD *)v148;
                                    v149 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v148,
                                             1);
                                    v7 = (*(_DWORD *)v148)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v148 + 8) + 48LL))(v148);
                                  }
                                  else
                                  {
                                    v149 = 0;
                                  }
                                  v150 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_180011940 + 40);
                                  v151 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v152 = v4[4];
                                  if ( v152 )
                                  {
                                    ++*(_DWORD *)v152;
                                    v153 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v152,
                                             1);
                                    v7 = (*(_DWORD *)v152)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v152 + 8) + 48LL))(v152);
                                  }
                                  else
                                  {
                                    v153 = 0;
                                  }
                                  v154 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                  if ( v222 )
                                    ++*v222;
                                  v155 = v154(1, 1);
                                  v156 = 0;
                                  v157 = v151(0, v153, 1, 0, v155, 0);
                                  v158 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v159 = v4[4];
                                  if ( v159 )
                                  {
                                    ++*(_DWORD *)v159;
                                    v156 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                             v208,
                                             v159,
                                             1);
                                    v7 = (*(_DWORD *)v159)-- == 1;
                                    if ( v7 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v159 + 8) + 48LL))(v159);
                                  }
                                  v160 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                  if ( v224 )
                                    ++*v224;
                                  v13 = 1;
                                  v161 = v160(1, 1);
                                  v14 = 0;
                                  v162 = v158(0, v156, 1, 0, v161, 0);
                                  v163 = v150(1, 2, v157, v162);
                                  v164 = v207(0, v149, 1, 0, v163, 0);
                                  if ( !v164 )
                                    goto LABEL_73;
                                  v165 = (_DWORD *)v164;
                                  v166 = v225;
                                  v225 = (_DWORD *)v164;
                                  if ( v166 )
                                  {
                                    v7 = (*v166)-- == 1;
                                    if ( v7 )
                                      (*(void (**)(void))(*((_QWORD *)v166 + 1) + 48LL))();
                                    v165 = v225;
                                    v167 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
                                    if ( !v225 )
                                    {
                                      v165 = 0;
                                      v168 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                      v169 = v4[4];
                                      if ( !v169 )
                                      {
LABEL_381:
                                        v170 = 0;
LABEL_386:
                                        v171 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                        if ( v222 )
                                          ++*v222;
                                        v13 = 1;
                                        v172 = v171(1, 1);
                                        v14 = 0;
                                        v173 = v168(0, v170, 1, 0, v172, 0);
                                        v174 = v167(v208, 2, v165, v173);
                                        if ( v174 )
                                        {
                                          v175 = v174;
                                          v176 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v174);
                                          v7 = (*(_DWORD *)v175)-- == 1;
                                          if ( v7 )
                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v175 + 8) + 48LL))(v175);
                                          if ( v176 == -1 )
                                            goto LABEL_413;
                                          if ( v176 )
                                          {
                                            v183 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                            v184 = v219;
                                            if ( !v219 )
                                            {
LABEL_400:
                                              if ( v213 )
                                                ++*v213;
                                              v71 = v183(1, 2);
                                              goto LABEL_157;
                                            }
LABEL_399:
                                            ++*v184;
                                            goto LABEL_400;
                                          }
                                          v177 = qword_180011940;
                                          v178 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
                                          v179 = v225;
                                          if ( v225 )
                                          {
                                            ++*v225;
                                            v177 = qword_180011940;
                                          }
                                          v180 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v177 + 48);
                                          v181 = v4[4];
                                          if ( v181 )
                                          {
                                            ++*(_DWORD *)v181;
                                            v182 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                                     v208,
                                                     v181,
                                                     1);
                                            v7 = (*(_DWORD *)v181)-- == 1;
                                            if ( v7 )
                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v181 + 8) + 48LL))(v181);
                                          }
                                          else
                                          {
                                            v182 = 0;
                                          }
                                          v185 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                          if ( v223 )
                                            ++*v223;
                                          v13 = 1;
                                          v186 = v185(1, 1);
                                          v14 = 0;
                                          v187 = v180(0, v182, 1, 0, v186, 0);
                                          v188 = v178(v208, 2, v179, v187);
                                          if ( v188 )
                                          {
                                            v189 = v188;
                                            v190 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v188);
                                            v7 = (*(_DWORD *)v189)-- == 1;
                                            if ( v7 )
                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v189 + 8) + 48LL))(v189);
                                            if ( v190 != -1 )
                                            {
                                              v183 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                                              if ( v190 )
                                              {
                                                v184 = v220;
                                                if ( !v220 )
                                                  goto LABEL_400;
                                              }
                                              else
                                              {
                                                v184 = v221;
                                                if ( !v221 )
                                                  goto LABEL_400;
                                              }
                                              goto LABEL_399;
                                            }
LABEL_413:
                                            v14 = 0;
                                            v38 = v211;
                                            if ( !v211 )
                                              goto LABEL_414;
                                            goto LABEL_74;
                                          }
                                        }
LABEL_73:
                                        v38 = v211;
                                        if ( !v211 )
                                          goto LABEL_414;
                                        goto LABEL_74;
                                      }
LABEL_384:
                                      ++*(_DWORD *)v169;
                                      v170 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(
                                               v208,
                                               v169,
                                               1);
                                      v7 = (*(_DWORD *)v169)-- == 1;
                                      if ( v7 )
                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v169 + 8) + 48LL))(v169);
                                      goto LABEL_386;
                                    }
                                  }
                                  else
                                  {
                                    v167 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
                                  }
                                  ++*v165;
                                  v168 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                                  v169 = v4[4];
                                  if ( !v169 )
                                    goto LABEL_381;
                                  goto LABEL_384;
                                }
                                v124 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v122, v123);
                                v7 = (*(_DWORD *)v122)-- == 1;
                                if ( v7 )
                                {
LABEL_321:
                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v122 + 8) + 48LL))(v122);
                                  if ( !v123 )
                                    goto LABEL_331;
                                  goto LABEL_329;
                                }
LABEL_326:
                                if ( !v123 )
                                  goto LABEL_331;
                                goto LABEL_329;
                              }
                            }
                            v124 = 0;
                            if ( !v122 )
                              goto LABEL_331;
                            v7 = (*(_DWORD *)v122)-- == 1;
                            if ( v7 )
                              goto LABEL_321;
                            goto LABEL_326;
                          }
                          v115 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v113, v114);
                          v7 = (*(_DWORD *)v113)-- == 1;
                          if ( v7 )
                          {
LABEL_297:
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v113 + 8) + 48LL))(v113);
                            if ( !v114 )
                              goto LABEL_307;
                            goto LABEL_305;
                          }
LABEL_302:
                          if ( !v114 )
                            goto LABEL_307;
                          goto LABEL_305;
                        }
                      }
                      v115 = 0;
                      if ( !v113 )
                        goto LABEL_307;
                      v7 = (*(_DWORD *)v113)-- == 1;
                      if ( v7 )
                        goto LABEL_297;
                      goto LABEL_302;
                    }
                    v106 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v104, v105);
                    v7 = (*(_DWORD *)v104)-- == 1;
                    if ( v7 )
                    {
LABEL_273:
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v104 + 8) + 48LL))(v104);
                      if ( !v105 )
                        goto LABEL_283;
                      goto LABEL_281;
                    }
LABEL_278:
                    if ( !v105 )
                      goto LABEL_283;
                    goto LABEL_281;
                  }
                }
                v106 = 0;
                if ( !v104 )
                  goto LABEL_283;
                v7 = (*(_DWORD *)v104)-- == 1;
                if ( v7 )
                  goto LABEL_273;
                goto LABEL_278;
              }
              v98 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v96, v97);
              v7 = (*v96)-- == 1;
              if ( v7 )
              {
LABEL_247:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v96 + 1) + 48LL))(v96);
                if ( !v97 )
                  goto LABEL_256;
                goto LABEL_254;
              }
            }
            else
            {
              v98 = 0;
              if ( !v96 )
                goto LABEL_256;
              v7 = (*v96)-- == 1;
              if ( v7 )
                goto LABEL_247;
            }
            if ( !v97 )
              goto LABEL_256;
            goto LABEL_254;
          }
          v95 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v93, v94);
          v7 = (*v93)-- == 1;
          if ( v7 )
          {
LABEL_233:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v93 + 1) + 48LL))(v93);
            if ( !v94 )
              goto LABEL_242;
            goto LABEL_240;
          }
        }
        else
        {
          v95 = 0;
          if ( !v93 )
            goto LABEL_242;
          v7 = (*v93)-- == 1;
          if ( v7 )
            goto LABEL_233;
        }
        if ( !v94 )
          goto LABEL_242;
        goto LABEL_240;
      }
      v92 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v90, v91);
      v7 = (*v90)-- == 1;
      if ( v7 )
      {
LABEL_219:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v90 + 1) + 48LL))(v90);
        if ( !v91 )
          goto LABEL_228;
        goto LABEL_226;
      }
    }
    else
    {
      v92 = 0;
      if ( !v90 )
        goto LABEL_228;
      v7 = (*v90)-- == 1;
      if ( v7 )
        goto LABEL_219;
    }
    if ( !v91 )
      goto LABEL_228;
    goto LABEL_226;
  }
  v14 = (_DWORD *)v4[13];
  if ( v14 )
    ++*v14;
  v13 = 2 - (v14 == 0);
  v38 = v211;
  if ( !v211 )
  {
LABEL_414:
    v15 = v212;
    if ( !v212 )
      goto LABEL_415;
    goto LABEL_16;
  }
LABEL_74:
  v7 = (*(_DWORD *)v38)-- == 1;
  if ( !v7 )
    goto LABEL_414;
  (*(void (**)(void))(*(_QWORD *)(v38 + 8) + 48LL))();
  v15 = v212;
  if ( !v212 )
  {
LABEL_415:
    v16 = v213;
    if ( !v213 )
      goto LABEL_418;
    goto LABEL_416;
  }
LABEL_16:
  v7 = (*v15)-- == 1;
  if ( !v7 )
    goto LABEL_415;
  (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
  v16 = v213;
  if ( !v213 )
    goto LABEL_418;
LABEL_416:
  v7 = (*v16)-- == 1;
  if ( v7 )
    (*(void (**)(void))(*((_QWORD *)v16 + 1) + 48LL))();
LABEL_418:
  v191 = v214;
  if ( v214 )
  {
    v7 = (*v214)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v191 + 1) + 48LL))();
  }
  v192 = v215;
  if ( v215 )
  {
    v7 = (*v215)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v192 + 1) + 48LL))();
  }
  v193 = v216;
  if ( v216 )
  {
    v7 = (*v216)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v193 + 1) + 48LL))();
  }
  v194 = v217;
  if ( v217 )
  {
    v7 = (*v217)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v194 + 1) + 48LL))();
  }
  v195 = v218;
  if ( v218 )
  {
    v7 = (*v218)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v195 + 1) + 48LL))();
  }
  v196 = v219;
  if ( v219 )
  {
    v7 = (*v219)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v196 + 1) + 48LL))();
  }
  v197 = v220;
  if ( v220 )
  {
    v7 = (*v220)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v197 + 1) + 48LL))();
  }
  v198 = v221;
  if ( v221 )
  {
    v7 = (*v221)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v198 + 1) + 48LL))();
  }
  v199 = v222;
  if ( v222 )
  {
    v7 = (*v222)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v199 + 1) + 48LL))();
  }
  v200 = v223;
  if ( v223 )
  {
    v7 = (*v223)-- == 1;
    if ( v7 )
      (*(void (**)(void))(*((_QWORD *)v200 + 1) + 48LL))();
  }
  v201 = v224;
  if ( v224 && (v7 = *v224 == 1, --*v224, v7) )
  {
    (*(void (**)(void))(*((_QWORD *)v201 + 1) + 48LL))();
    v202 = v225;
    if ( !v225 )
      goto LABEL_452;
  }
  else
  {
    v202 = v225;
    if ( !v225 )
      goto LABEL_452;
  }
  v7 = (*v202)-- == 1;
  if ( v7 )
  {
    (*(void (**)(void))(*((_QWORD *)v202 + 1) + 48LL))();
    if ( v13 == 1 )
      goto LABEL_453;
    goto LABEL_459;
  }
LABEL_452:
  if ( v13 == 1 )
  {
LABEL_453:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_459:
  if ( v14 )
    return v14;
  v14 = *(_DWORD **)(qword_180011940 + 224);
  if ( v14 )
  {
    ++*v14;
    return v14;
  }
  return 0;
}


// 0x18000a9a0 CardMasterMergeLogic_get_can_eliminate_cells

void *__fastcall CardMasterMergeLogic_get_can_eliminate_cells(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  __int64 v7; // rax
  int v8; // ebp
  _DWORD *v9; // rcx
  bool v10; // zf
  __int64 (__fastcall *v11)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  _DWORD *v12; // rbx
  __int64 v13; // rsi
  __int64 v14; // rdi
  __int64 v15; // rax
  __int64 v16; // rdi
  __int64 v17; // rax
  __int64 v18; // r14
  __int64 v19; // rax
  _DWORD *v20; // rcx
  __int64 (__fastcall *v21)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v22; // rsi
  __int64 v23; // rbx
  __int64 v24; // rdi
  __int64 (__fastcall *v25)(__int64, __int64); // rax
  _BOOL8 v26; // rbx
  __int64 v27; // rax
  __int64 v28; // rax
  __int64 v29; // rsi
  int v30; // edi
  __int64 (__fastcall *v31)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v32; // rsi
  __int64 v33; // rbx
  __int64 v34; // rdi
  __int64 (__fastcall *v35)(__int64, __int64); // rax
  __int64 v36; // rax
  __int64 v37; // rax
  _DWORD *v38; // rcx
  _DWORD *v39; // rcx
  _DWORD *v40; // rcx
  _DWORD *v41; // rcx
  _BYTE v43[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v44; // [rsp+38h] [rbp-70h]
  _QWORD *v45; // [rsp+48h] [rbp-60h]
  _DWORD *v46; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v47; // [rsp+58h] [rbp-50h]
  _DWORD *v48; // [rsp+60h] [rbp-48h]
  _DWORD *v49; // [rsp+68h] [rbp-40h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v43, 0, 64);
  v44 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v45 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v43, args, 2, &v46) )
    return 0;
  v6 = 0;
  v7 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
  v8 = 1;
  if ( !v7 )
    goto LABEL_78;
  v9 = v48;
  v48 = (_DWORD *)v7;
  if ( v9 )
  {
    v10 = (*v9)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v9 + 1) + 48LL))();
  }
  v11 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
  v12 = v47;
  if ( v47 )
    ++*v47;
  v13 = v4[3];
  if ( !v13 )
  {
    v14 = 0;
    if ( !v12 )
      goto LABEL_20;
    v10 = (*v12)-- == 1;
    if ( v10 )
      goto LABEL_13;
LABEL_17:
    if ( !v13 )
      goto LABEL_20;
    goto LABEL_18;
  }
  ++*(_DWORD *)v13;
  if ( !v12 )
  {
    v14 = 0;
    v10 = (*(_DWORD *)v13)-- == 1;
    if ( !v10 )
      goto LABEL_20;
    goto LABEL_19;
  }
  v14 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v12, v13);
  v10 = (*v12)-- == 1;
  if ( !v10 )
    goto LABEL_17;
LABEL_13:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v12 + 1) + 48LL))(v12);
  if ( !v13 )
    goto LABEL_20;
LABEL_18:
  v10 = (*(_DWORD *)v13)-- == 1;
  if ( v10 )
LABEL_19:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
LABEL_20:
  v6 = 0;
  v15 = v11(0, v14, 0, 0, 0, 0);
  if ( !v15 )
    goto LABEL_78;
  v16 = v15;
  v17 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v15);
  if ( !v17 )
  {
    v6 = 0;
    v38 = v46;
    if ( !v46 )
      goto LABEL_79;
    goto LABEL_70;
  }
  v18 = v17;
  v10 = (*(_DWORD *)v16)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
  while ( 1 )
  {
    v19 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v18);
    if ( !v19 )
      break;
    v20 = v49;
    v49 = (_DWORD *)v19;
    if ( v20 )
    {
      v10 = (*v20)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
    }
    v21 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v22 = v46;
    if ( v46 )
      ++*v46;
    v23 = v4[4];
    if ( !v23 )
    {
      v24 = 0;
      if ( !v22 )
        goto LABEL_39;
      v10 = (*v22)-- == 1;
      if ( !v10 )
      {
LABEL_37:
        if ( !v23 )
          goto LABEL_39;
        goto LABEL_38;
      }
LABEL_33:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v22 + 1) + 48LL))(v22);
      if ( !v23 )
        goto LABEL_39;
LABEL_38:
      v10 = (*(_DWORD *)v23)-- == 1;
      if ( v10 )
        goto LABEL_55;
      goto LABEL_39;
    }
    ++*(_DWORD *)v23;
    if ( v22 )
    {
      v24 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v22, v23);
      v10 = (*v22)-- == 1;
      if ( !v10 )
        goto LABEL_37;
      goto LABEL_33;
    }
    v24 = 0;
    v10 = (*(_DWORD *)v23)-- == 1;
    if ( v10 )
LABEL_55:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v23 + 8) + 48LL))(v23);
LABEL_39:
    v25 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v49 )
      ++*v49;
    LODWORD(v26) = 1;
    v27 = v25(1, 1);
    v28 = v21(0, v24, 1, 0, v27, 0);
    if ( !v28 )
      goto LABEL_74;
    v29 = v28;
    v30 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
    v10 = (*(_DWORD *)v29)-- == 1;
    if ( v10 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
      if ( v30 )
      {
LABEL_44:
        if ( v30 == -1 )
          goto LABEL_74;
        v31 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v32 = v48;
        if ( v48 )
          ++*v48;
        v33 = v4[5];
        if ( v33 )
        {
          ++*(_DWORD *)v33;
          if ( !v32 )
          {
            v34 = 0;
            v10 = (*(_DWORD *)v33)-- == 1;
            if ( !v10 )
              goto LABEL_60;
            goto LABEL_66;
          }
          v34 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v32, v33);
          v10 = (*v32)-- == 1;
          if ( !v10 )
            goto LABEL_58;
        }
        else
        {
          v34 = 0;
          if ( !v32 )
            goto LABEL_60;
          v10 = (*v32)-- == 1;
          if ( !v10 )
          {
LABEL_58:
            if ( !v33 )
              goto LABEL_60;
LABEL_59:
            v10 = (*(_DWORD *)v33)-- == 1;
            if ( !v10 )
              goto LABEL_60;
LABEL_66:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v33 + 8) + 48LL))(v33);
            goto LABEL_60;
          }
        }
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v32 + 1) + 48LL))(v32);
        if ( v33 )
          goto LABEL_59;
LABEL_60:
        v35 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        if ( v49 )
          ++*v49;
        LODWORD(v26) = 1;
        v36 = v35(1, 1);
        v37 = v31(0, v34, 1, 0, v36, 0);
        if ( !v37 )
          goto LABEL_74;
        v10 = (*(_DWORD *)v37)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
      }
    }
    else if ( v30 )
    {
      goto LABEL_44;
    }
  }
  v26 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
LABEL_74:
  v10 = (*(_DWORD *)v18)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v18 + 8) + 48LL))(v18);
  v8 = 1;
  if ( v26 )
  {
    v6 = 0;
LABEL_78:
    v38 = v46;
    if ( !v46 )
    {
LABEL_79:
      v39 = v47;
      if ( v47 )
        goto LABEL_80;
      goto LABEL_82;
    }
  }
  else
  {
    v6 = v48;
    if ( v48 )
      ++*v48;
    v8 = 2;
    if ( !v6 )
      v8 = 1;
    v38 = v46;
    if ( !v46 )
      goto LABEL_79;
  }
LABEL_70:
  v10 = (*v38)-- == 1;
  if ( !v10 )
    goto LABEL_79;
  (*(void (**)(void))(*((_QWORD *)v38 + 1) + 48LL))();
  v39 = v47;
  if ( v47 )
  {
LABEL_80:
    v10 = (*v39)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v39 + 1) + 48LL))();
  }
LABEL_82:
  v40 = v48;
  if ( v48 )
  {
    v10 = (*v48)-- == 1;
    if ( v10 )
    {
      (*(void (**)(void))(*((_QWORD *)v40 + 1) + 48LL))();
      v41 = v49;
      if ( !v49 )
        goto LABEL_86;
LABEL_85:
      v10 = (*v41)-- == 1;
      if ( !v10 )
        goto LABEL_86;
      (*(void (**)(void))(*((_QWORD *)v41 + 1) + 48LL))();
      if ( v8 != 1 )
        goto LABEL_93;
LABEL_87:
      (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
      return 0;
    }
  }
  v41 = v49;
  if ( v49 )
    goto LABEL_85;
LABEL_86:
  if ( v8 == 1 )
    goto LABEL_87;
LABEL_93:
  if ( !v6 )
  {
    v6 = *(_DWORD **)(qword_180011940 + 224);
    if ( v6 )
    {
      ++*v6;
      return v6;
    }
    return 0;
  }
  return v6;
}


// 0x18000aeb0 CardMasterMergeLogic_is_cell_can_eliminate

void *__fastcall CardMasterMergeLogic_is_cell_can_eliminate(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  _DWORD *v12; // r8
  int v13; // ebx
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  _DWORD *v17; // rdi
  int v18; // eax
  _DWORD *v19; // rcx
  int v20; // esi
  __int64 v21; // rsi
  __int64 v22; // rax
  int v23; // edi
  _DWORD *v24; // rsi
  __int64 (__fastcall *v25)(_DWORD *, __int64); // rax
  _DWORD *v26; // rcx
  __int64 v27; // rax
  __int64 v28; // rdi
  __int64 v29; // rbp
  bool v30; // cf
  _DWORD *v31; // rcx
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 (__fastcall *v33)(_BYTE *, __int64, __int64, __int64); // rdi
  __int64 v34; // rsi
  __int64 v35; // r14
  _DWORD *v36; // rcx
  _DWORD *v37; // rcx
  __int64 (__fastcall *v38)(__int64, __int64, __int64); // rbp
  __int64 (__fastcall *v39)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v40; // rsi
  __int64 v41; // rbx
  __int64 v42; // rdi
  __int64 (__fastcall *v43)(__int64, __int64); // rax
  _DWORD *v44; // r8
  _DWORD *v45; // r9
  __int64 v46; // rax
  __int64 v47; // rax
  __int64 v48; // rax
  __int64 v49; // r14
  _DWORD *v50; // rsi
  __int64 v51; // rdi
  __int64 v52; // rbx
  _DWORD *v53; // rcx
  _DWORD *v54; // rcx
  _BYTE v56[8]; // [rsp+30h] [rbp-88h] BYREF
  __int64 v57; // [rsp+38h] [rbp-80h]
  _QWORD *v58; // [rsp+48h] [rbp-70h]
  _DWORD *v59; // [rsp+50h] [rbp-68h] BYREF
  _DWORD *v60; // [rsp+58h] [rbp-60h]
  _DWORD *v61; // [rsp+60h] [rbp-58h]
  _DWORD *v62; // [rsp+68h] [rbp-50h]
  __int64 (__fastcall *v63)(_BYTE *, __int64, __int64, __int64); // [rsp+70h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v56, 0, 64);
  v57 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v58 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v56, args, 2, &v59) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v60;
  if ( v60 )
    ++*v60;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
LABEL_31:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
    goto LABEL_31;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v10 = (*v7)-- == 1;
  if ( !v10 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v12 = (_DWORD *)v4[4];
  if ( v12 )
    ++*v12;
  v13 = 1;
  v14 = v11(1, 1);
  v15 = 0;
  v16 = v6(0, v9, 1, 0, v14, 0);
  if ( v16 )
  {
    v17 = (_DWORD *)v16;
    v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
    if ( v18 < 0 )
      goto LABEL_66;
    if ( v18 )
      goto LABEL_20;
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
    v15 = 0;
    v22 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( v22 )
    {
      v17 = (_DWORD *)v22;
      if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v22) < 0 )
        goto LABEL_66;
LABEL_20:
      v19 = v61;
      v61 = v17;
      if ( v19 )
      {
        v10 = (*v19)-- == 1;
        if ( v10 )
          (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
        v17 = v61;
        if ( !v61 )
          goto LABEL_66;
      }
      ++*v17;
      v20 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v17);
      v10 = (*v17)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
      if ( v20 < 0 )
        goto LABEL_66;
      if ( v20 )
      {
        v21 = *(_QWORD *)(qword_180011940 + 240);
        if ( !v21 )
          goto LABEL_66;
      }
      else
      {
        v21 = *(_QWORD *)(qword_180011940 + 232);
        if ( !v21 )
          goto LABEL_66;
      }
      ++*(_DWORD *)v21;
      v23 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v21);
      v10 = (*(_DWORD *)v21)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
      if ( v23 == -1 )
        goto LABEL_66;
      if ( v23 )
      {
        v15 = (_DWORD *)v4[5];
        if ( v15 )
          ++*v15;
        v30 = v15 == 0;
        goto LABEL_104;
      }
      v24 = v61;
      if ( v61 )
        ++*v61;
      v25 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
      v26 = (_DWORD *)v4[6];
      if ( v26 )
        ++*v26;
      v27 = v25(v26, 30);
      v28 = v27;
      if ( v24 && v27 )
      {
        v29 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v24, v27);
        v10 = (*v24)-- == 1;
        if ( v10 )
LABEL_55:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v24 + 1) + 48LL))(v24);
      }
      else
      {
        v29 = 0;
        if ( v24 )
        {
          v10 = (*v24)-- == 1;
          if ( v10 )
            goto LABEL_55;
        }
      }
      if ( v28 )
      {
        v10 = (*(_DWORD *)v28)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
      }
      if ( v29 )
      {
        v31 = v62;
        v62 = (_DWORD *)v29;
        if ( v31 )
        {
          v10 = (*v31)-- == 1;
          if ( v10 )
            (*(void (**)(void))(*((_QWORD *)v31 + 1) + 48LL))();
        }
        v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v33 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64, __int64))(qword_180011940 + 64);
        v34 = v4[7];
        if ( v34 )
        {
          ++*(_DWORD *)v34;
          v35 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v56, v34, 1);
          v10 = (*(_DWORD *)v34)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v34 + 8) + 48LL))(v34);
        }
        else
        {
          v35 = 0;
        }
        v38 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
        v39 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v40 = v62;
        if ( v62 )
          ++*v62;
        v41 = v4[3];
        v63 = v33;
        if ( v41 )
        {
          ++*(_DWORD *)v41;
          if ( !v40 )
          {
            v42 = 0;
LABEL_83:
            v10 = (*(_DWORD *)v41)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
LABEL_85:
            v43 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            v44 = (_DWORD *)v4[8];
            if ( v44 )
              ++*v44;
            v45 = (_DWORD *)v4[9];
            if ( v45 )
              ++*v45;
            v46 = v43(1, 2);
            v47 = v39(0, v42, 1, 0, v46, 0);
            v48 = v38(1, 1, v47);
            v49 = v32(0, v35, 1, 0, v48, 0);
            v50 = v59;
            if ( v59 )
              ++*v59;
            v51 = v4[10];
            if ( v51 )
            {
              ++*(_DWORD *)v51;
              if ( !v50 )
              {
                v52 = 0;
                goto LABEL_101;
              }
              v52 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v50, v51);
              v10 = (*v50)-- == 1;
              if ( v10 )
                goto LABEL_94;
            }
            else
            {
              v52 = 0;
              if ( !v50 )
              {
LABEL_103:
                v15 = (_DWORD *)v63(v56, 5, v49, v52);
                v30 = v15 == 0;
LABEL_104:
                v13 = 2 - v30;
                goto LABEL_105;
              }
              v10 = (*v50)-- == 1;
              if ( v10 )
              {
LABEL_94:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v50 + 1) + 48LL))(v50);
                if ( !v51 )
                  goto LABEL_103;
LABEL_101:
                v10 = (*(_DWORD *)v51)-- == 1;
                if ( v10 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v51 + 8) + 48LL))(v51);
                goto LABEL_103;
              }
            }
            if ( !v51 )
              goto LABEL_103;
            goto LABEL_101;
          }
          v42 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v40, v41);
          v10 = (*v40)-- == 1;
          if ( v10 )
          {
LABEL_76:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
            if ( !v41 )
              goto LABEL_85;
            goto LABEL_83;
          }
        }
        else
        {
          v42 = 0;
          if ( !v40 )
            goto LABEL_85;
          v10 = (*v40)-- == 1;
          if ( v10 )
            goto LABEL_76;
        }
        if ( !v41 )
          goto LABEL_85;
        goto LABEL_83;
      }
LABEL_66:
      v15 = 0;
      v36 = v59;
      if ( !v59 )
        goto LABEL_106;
      goto LABEL_67;
    }
  }
LABEL_105:
  v36 = v59;
  if ( !v59 )
  {
LABEL_106:
    v37 = v60;
    if ( !v60 )
      goto LABEL_109;
    goto LABEL_107;
  }
LABEL_67:
  v10 = (*v36)-- == 1;
  if ( !v10 )
    goto LABEL_106;
  (*(void (**)(void))(*((_QWORD *)v36 + 1) + 48LL))();
  v37 = v60;
  if ( !v60 )
    goto LABEL_109;
LABEL_107:
  v10 = (*v37)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v37 + 1) + 48LL))();
LABEL_109:
  v53 = v61;
  if ( v61 && (v10 = *v61 == 1, --*v61, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v53 + 1) + 48LL))();
    v54 = v62;
    if ( !v62 )
      goto LABEL_113;
  }
  else
  {
    v54 = v62;
    if ( !v62 )
      goto LABEL_113;
  }
  v10 = (*v54)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v54 + 1) + 48LL))();
    if ( v13 == 1 )
      goto LABEL_114;
    goto LABEL_120;
  }
LABEL_113:
  if ( v13 == 1 )
  {
LABEL_114:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_120:
  if ( v15 )
    return v15;
  v15 = *(_DWORD **)(qword_180011940 + 224);
  if ( v15 )
  {
    ++*v15;
    return v15;
  }
  return 0;
}


// 0x18000b4a0 CardMasterMergeLogic_update_temp_cell_cards

void *__fastcall CardMasterMergeLogic_update_temp_cell_cards(void *frame, void *args)
{
  _QWORD *v4; // rbp
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  _DWORD *v8; // rbx
  _DWORD *v9; // rsi
  __int64 v10; // rdi
  bool v11; // zf
  __int64 v12; // rbx
  int v13; // r15d
  _DWORD *v14; // rcx
  _DWORD *v15; // rbx
  _DWORD *v16; // rsi
  __int64 v17; // rdi
  __int64 v18; // rbx
  _DWORD *v19; // rcx
  _DWORD *v20; // rcx
  _DWORD *v21; // rcx
  _DWORD *v22; // rsi
  int v23; // edi
  __int64 v24; // rsi
  int v25; // eax
  int v26; // edi
  _DWORD *v27; // rsi
  __int64 (__fastcall *v28)(_DWORD *, __int64); // rax
  _DWORD *v29; // rcx
  __int64 v30; // rax
  __int64 v31; // rdi
  __int64 v32; // rbx
  _DWORD *v33; // rsi
  int v34; // edi
  _DWORD *v35; // rcx
  _DWORD *v36; // rsi
  __int64 (__fastcall *v37)(_DWORD *, __int64); // rax
  _DWORD *v38; // rcx
  __int64 v39; // rax
  __int64 v40; // rdi
  __int64 v41; // rbx
  _DWORD *v42; // rcx
  __int64 (__fastcall *v43)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 (__fastcall *v44)(char *, __int64, __int64, __int64); // r12
  _DWORD *v45; // rbx
  __int64 v46; // rdi
  __int64 v47; // rsi
  __int64 (__fastcall *v48)(__int64, __int64); // rax
  _DWORD *v49; // r8
  __int64 v50; // rax
  __int64 v51; // r14
  __int64 (__fastcall *v52)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v53; // rdi
  __int64 v54; // rsi
  __int64 v55; // rbx
  __int64 (__fastcall *v56)(__int64, __int64); // rax
  _DWORD *v57; // r8
  __int64 v58; // rax
  __int64 v59; // rax
  __int64 v60; // rax
  __int64 v61; // rdi
  int v62; // esi
  _DWORD *v63; // r13
  _DWORD *v64; // rbx
  __int64 (__fastcall *v65)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v66; // rsi
  _DWORD *v67; // rcx
  _DWORD *v68; // rcx
  _DWORD *v69; // rcx
  _DWORD *v70; // rcx
  _DWORD *v71; // rcx
  _DWORD *v72; // rcx
  __int64 (__fastcall *v73)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v74)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v75; // rdi
  __int64 v76; // rsi
  __int64 v77; // rbx
  __int64 (__fastcall *v78)(__int64, __int64); // rax
  _DWORD *v79; // r8
  _DWORD *v80; // r9
  __int64 v81; // rax
  __int64 v82; // rdi
  __int64 v83; // rax
  __int64 v84; // rax
  __int64 v85; // rbx
  __int64 v86; // rsi
  __int64 v87; // r14
  __int64 (__fastcall *v88)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v89)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v90; // rdi
  __int64 v91; // rsi
  __int64 v92; // rbx
  __int64 (__fastcall *v93)(__int64, __int64); // rax
  _DWORD *v94; // r8
  _DWORD *v95; // r9
  __int64 (__fastcall *v96)(__int64, __int64, __int64); // rsi
  __int64 v97; // rax
  __int64 v98; // rax
  __int64 v99; // rax
  __int64 v100; // rax
  __int64 v101; // rax
  __int64 v102; // rbx
  _DWORD *v103; // rdi
  int v104; // esi
  __int64 (__fastcall *v105)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  _DWORD *v106; // rbx
  __int64 v107; // rsi
  __int64 v108; // rdi
  __int64 v109; // rax
  _DWORD *v110; // rbx
  _DWORD *v111; // rdi
  __int64 v112; // rsi
  __int64 v113; // rbx
  _DWORD *v114; // rdi
  int v115; // r14d
  _DWORD *v116; // rbx
  _DWORD *v117; // rdi
  __int64 v118; // rsi
  __int64 v119; // rbx
  _DWORD *v120; // rdi
  int v121; // r14d
  __int64 (__fastcall *v122)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v123; // rbx
  __int64 v124; // rsi
  __int64 v125; // r14
  __int64 (__fastcall *v126)(__int64, __int64, __int64); // r13
  _DWORD *v127; // rdi
  _DWORD *v128; // rsi
  __int64 v129; // rbx
  __int64 v130; // rax
  __int64 v131; // rax
  __int64 (__fastcall *v132)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v133; // rbx
  __int64 v134; // rsi
  __int64 v135; // r12
  __int64 (__fastcall *v136)(__int64, __int64, __int64); // rdi
  _DWORD *v137; // rbp
  _DWORD *v138; // rsi
  __int64 v139; // rbx
  __int64 v140; // rax
  __int64 v141; // rax
  __int64 v142; // [rsp+38h] [rbp-C0h]
  __int64 v143; // [rsp+38h] [rbp-C0h]
  char v144[8]; // [rsp+40h] [rbp-B8h] BYREF
  __int64 v145; // [rsp+48h] [rbp-B0h]
  _QWORD *v146; // [rsp+58h] [rbp-A0h]
  _DWORD *v147; // [rsp+60h] [rbp-98h] BYREF
  _DWORD *v148; // [rsp+68h] [rbp-90h]
  _DWORD *v149; // [rsp+70h] [rbp-88h]
  _DWORD *v150; // [rsp+78h] [rbp-80h]
  _DWORD *v151; // [rsp+80h] [rbp-78h]
  _DWORD *v152; // [rsp+88h] [rbp-70h]
  _DWORD *v153; // [rsp+90h] [rbp-68h]
  _DWORD *v154; // [rsp+98h] [rbp-60h]
  _DWORD *v155; // [rsp+A0h] [rbp-58h]
  __int64 (__fastcall *v156)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+A8h] [rbp-50h]
  __int64 (__fastcall *v157)(__int64, __int64, __int64); // [rsp+B0h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v144, 0, 96);
  v145 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v146 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v144, args, 4, &v147) )
    return 0;
  v8 = v148;
  if ( v148 )
    ++*v148;
  v9 = v149;
  if ( !v149 )
  {
    v10 = 0;
    if ( !v8 )
      goto LABEL_17;
    v11 = (*v8)-- == 1;
    if ( v11 )
    {
LABEL_11:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
      if ( !v9 )
      {
LABEL_17:
        v12 = v4[3];
        if ( v12 )
          goto LABEL_18;
LABEL_24:
        v6 = 0;
        if ( !v10 )
        {
          v13 = 1;
          v19 = v147;
          if ( !v147 )
            goto LABEL_178;
          goto LABEL_52;
        }
        v11 = (*(_DWORD *)v10)-- == 1;
        if ( v11 )
        {
LABEL_20:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
          if ( !v12 )
          {
LABEL_28:
            v13 = 1;
            if ( !v6 )
              goto LABEL_263;
            goto LABEL_29;
          }
          goto LABEL_27;
        }
LABEL_26:
        if ( !v12 )
          goto LABEL_28;
LABEL_27:
        v11 = (*(_DWORD *)v12)-- == 1;
        if ( !v11 )
          goto LABEL_28;
        goto LABEL_40;
      }
      goto LABEL_16;
    }
LABEL_15:
    if ( !v9 )
      goto LABEL_17;
LABEL_16:
    v11 = (*v9)-- == 1;
    if ( !v11 )
      goto LABEL_17;
    goto LABEL_23;
  }
  ++*v149;
  if ( v8 )
  {
    v10 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v8, v9);
    v11 = (*v8)-- == 1;
    if ( v11 )
      goto LABEL_11;
    goto LABEL_15;
  }
  v10 = 0;
  v11 = (*v9)-- == 1;
  if ( !v11 )
    goto LABEL_17;
LABEL_23:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9);
  v12 = v4[3];
  if ( !v12 )
    goto LABEL_24;
LABEL_18:
  ++*(_DWORD *)v12;
  if ( v10 )
  {
    v6 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v10, v12);
    v11 = (*(_DWORD *)v10)-- == 1;
    if ( v11 )
      goto LABEL_20;
    goto LABEL_26;
  }
  v6 = 0;
  v11 = (*(_DWORD *)v12)-- == 1;
  if ( !v11 )
    goto LABEL_28;
LABEL_40:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  v13 = 1;
  if ( !v6 )
    goto LABEL_263;
LABEL_29:
  v14 = v151;
  v151 = v6;
  if ( v14 )
  {
    v11 = (*v14)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v14 + 1) + 48LL))();
  }
  v15 = v148;
  if ( v148 )
    ++*v148;
  v16 = v150;
  if ( !v150 )
  {
    v17 = 0;
    if ( !v15 )
      goto LABEL_46;
    v11 = (*v15)-- == 1;
    if ( v11 )
    {
LABEL_37:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v15 + 1) + 48LL))(v15);
      if ( !v16 )
      {
LABEL_46:
        v18 = v4[3];
        if ( v18 )
          goto LABEL_47;
LABEL_57:
        v6 = 0;
        if ( !v17 )
          goto LABEL_177;
        v11 = (*(_DWORD *)v17)-- == 1;
        if ( v11 )
        {
LABEL_49:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
          if ( !v18 )
          {
LABEL_61:
            if ( !v6 )
              goto LABEL_263;
            goto LABEL_62;
          }
          goto LABEL_60;
        }
LABEL_59:
        if ( !v18 )
          goto LABEL_61;
LABEL_60:
        v11 = (*(_DWORD *)v18)-- == 1;
        if ( !v11 )
          goto LABEL_61;
        goto LABEL_73;
      }
      goto LABEL_45;
    }
LABEL_44:
    if ( !v16 )
      goto LABEL_46;
LABEL_45:
    v11 = (*v16)-- == 1;
    if ( !v11 )
      goto LABEL_46;
    goto LABEL_56;
  }
  ++*v150;
  if ( v15 )
  {
    v17 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v15, v16);
    v11 = (*v15)-- == 1;
    if ( v11 )
      goto LABEL_37;
    goto LABEL_44;
  }
  v17 = 0;
  v11 = (*v16)-- == 1;
  if ( !v11 )
    goto LABEL_46;
LABEL_56:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v16 + 1) + 48LL))(v16);
  v18 = v4[3];
  if ( !v18 )
    goto LABEL_57;
LABEL_47:
  ++*(_DWORD *)v18;
  if ( v17 )
  {
    v6 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v17, v18);
    v11 = (*(_DWORD *)v17)-- == 1;
    if ( v11 )
      goto LABEL_49;
    goto LABEL_59;
  }
  v6 = 0;
  v11 = (*(_DWORD *)v18)-- == 1;
  if ( !v11 )
    goto LABEL_61;
LABEL_73:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v18 + 8) + 48LL))(v18);
  if ( !v6 )
    goto LABEL_263;
LABEL_62:
  v21 = v152;
  v152 = v6;
  if ( v21 )
  {
    v11 = (*v21)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v21 + 1) + 48LL))();
  }
  v22 = v151;
  if ( !v151 )
    goto LABEL_263;
  ++*v151;
  v23 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v22);
  v11 = (*v22)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v22 + 1) + 48LL))(v22);
  if ( v23 < 0 )
    goto LABEL_263;
  if ( v23 )
  {
    v24 = *(_QWORD *)(qword_180011940 + 240);
    if ( !v24 )
      goto LABEL_263;
  }
  else
  {
    v24 = *(_QWORD *)(qword_180011940 + 232);
    if ( !v24 )
      goto LABEL_263;
  }
  ++*(_DWORD *)v24;
  v25 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v24);
  if ( v25 < 0 )
    goto LABEL_263;
  if ( !v25 )
  {
    v11 = (*(_DWORD *)v24)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
    v33 = v152;
    if ( !v152 )
      goto LABEL_263;
    ++*v152;
    v34 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v33);
    v11 = (*v33)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v33 + 1) + 48LL))(v33);
    if ( v34 < 0 )
      goto LABEL_263;
    if ( v34 )
    {
      v24 = *(_QWORD *)(qword_180011940 + 240);
      if ( !v24 )
        goto LABEL_263;
    }
    else
    {
      v24 = *(_QWORD *)(qword_180011940 + 232);
      if ( !v24 )
        goto LABEL_263;
    }
    ++*(_DWORD *)v24;
    if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v24) < 0 )
      goto LABEL_263;
  }
  v26 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v24);
  v11 = (*(_DWORD *)v24)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
  if ( v26 == -1 )
    goto LABEL_263;
  if ( v26 )
  {
LABEL_174:
    v6 = *(_DWORD **)(qword_180011940 + 224);
    if ( v6 )
      ++*v6;
    v13 = 2 - (v6 == 0);
    goto LABEL_177;
  }
  v27 = v151;
  if ( v151 )
    ++*v151;
  v28 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
  v29 = (_DWORD *)v4[4];
  if ( v29 )
    ++*v29;
  v30 = v28(v29, 30);
  v31 = v30;
  if ( v27 && v30 )
  {
    v32 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v27, v30);
    v11 = (*v27)-- == 1;
    if ( v11 )
LABEL_101:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v27 + 1) + 48LL))(v27);
  }
  else
  {
    v32 = 0;
    if ( v27 )
    {
      v11 = (*v27)-- == 1;
      if ( v11 )
        goto LABEL_101;
    }
  }
  if ( v31 )
  {
    v11 = (*(_DWORD *)v31)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v31 + 8) + 48LL))(v31);
  }
  if ( !v32 )
    goto LABEL_263;
  v35 = v153;
  v153 = (_DWORD *)v32;
  if ( v35 )
  {
    v11 = (*v35)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v35 + 1) + 48LL))();
  }
  v36 = v152;
  if ( v152 )
    ++*v152;
  v37 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 144);
  v38 = (_DWORD *)v4[4];
  if ( v38 )
    ++*v38;
  v39 = v37(v38, 30);
  v40 = v39;
  if ( v36 && v39 )
  {
    v41 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v36, v39);
    v11 = (*v36)-- == 1;
    if ( v11 )
LABEL_119:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v36 + 1) + 48LL))(v36);
  }
  else
  {
    v41 = 0;
    if ( v36 )
    {
      v11 = (*v36)-- == 1;
      if ( v11 )
        goto LABEL_119;
    }
  }
  if ( v40 )
  {
    v11 = (*(_DWORD *)v40)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
  }
  if ( !v41 )
    goto LABEL_263;
  v42 = v154;
  v154 = (_DWORD *)v41;
  if ( v42 )
  {
    v11 = (*v42)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v42 + 1) + 48LL))();
  }
  v43 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v44 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_180011940 + 64);
  v45 = v153;
  if ( v153 )
    ++*v153;
  v46 = v4[5];
  if ( !v46 )
  {
    v47 = 0;
    if ( !v45 )
      goto LABEL_144;
    v11 = (*v45)-- == 1;
    if ( v11 )
    {
LABEL_132:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v45 + 1) + 48LL))(v45);
      if ( !v46 )
        goto LABEL_144;
      goto LABEL_142;
    }
LABEL_139:
    if ( !v46 )
      goto LABEL_144;
    goto LABEL_142;
  }
  ++*(_DWORD *)v46;
  if ( v45 )
  {
    v47 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v45, v46);
    v11 = (*v45)-- == 1;
    if ( v11 )
      goto LABEL_132;
    goto LABEL_139;
  }
  v47 = 0;
LABEL_142:
  v11 = (*(_DWORD *)v46)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
LABEL_144:
  v48 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v49 = (_DWORD *)v4[6];
  if ( v49 )
    ++*v49;
  v50 = v48(1, 1);
  v51 = v43(0, v47, 1, 0, v50, 0);
  v52 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v53 = v154;
  if ( v154 )
    ++*v154;
  v54 = v4[5];
  if ( !v54 )
  {
    v55 = 0;
    if ( !v53 )
      goto LABEL_160;
    v11 = (*v53)-- == 1;
    if ( v11 )
    {
LABEL_151:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v53 + 1) + 48LL))(v53);
      if ( !v54 )
        goto LABEL_160;
      goto LABEL_158;
    }
LABEL_155:
    if ( !v54 )
      goto LABEL_160;
    goto LABEL_158;
  }
  ++*(_DWORD *)v54;
  if ( v53 )
  {
    v55 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v53, v54);
    v11 = (*v53)-- == 1;
    if ( v11 )
      goto LABEL_151;
    goto LABEL_155;
  }
  v55 = 0;
LABEL_158:
  v11 = (*(_DWORD *)v54)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v54 + 8) + 48LL))(v54);
LABEL_160:
  v56 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v57 = (_DWORD *)v4[6];
  if ( v57 )
    ++*v57;
  v13 = 1;
  v58 = v56(1, 1);
  v6 = 0;
  v59 = v52(0, v55, 1, 0, v58, 0);
  v60 = v44(v144, 3, v51, v59);
  if ( !v60 )
  {
LABEL_177:
    v19 = v147;
    if ( !v147 )
      goto LABEL_178;
    goto LABEL_52;
  }
  v61 = v60;
  v62 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v60);
  v11 = (*(_DWORD *)v61)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
  if ( v62 == -1 )
  {
LABEL_263:
    v6 = 0;
    v19 = v147;
    if ( !v147 )
      goto LABEL_178;
    goto LABEL_52;
  }
  if ( v62 )
    goto LABEL_174;
  v63 = v154;
  if ( v154 )
    ++*v154;
  v64 = (_DWORD *)v4[8];
  if ( v64 )
    ++*v64;
  v65 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v66 = v4[7];
  v157 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 32);
  v155 = v64;
  if ( v66 )
  {
    ++*(_DWORD *)v66;
    v142 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v144, v66, 1);
    v11 = (*(_DWORD *)v66)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
  }
  else
  {
    v142 = 0;
  }
  v73 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v74 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v75 = v154;
  if ( v154 )
    ++*v154;
  v76 = v4[5];
  if ( !v76 )
  {
    v77 = 0;
    if ( !v75 )
      goto LABEL_223;
    v11 = (*v75)-- == 1;
    if ( v11 )
    {
LABEL_214:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v75 + 1) + 48LL))(v75);
      if ( !v76 )
        goto LABEL_223;
      goto LABEL_221;
    }
LABEL_218:
    if ( !v76 )
      goto LABEL_223;
    goto LABEL_221;
  }
  ++*(_DWORD *)v76;
  if ( v75 )
  {
    v77 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v75, v76);
    v11 = (*v75)-- == 1;
    if ( v11 )
      goto LABEL_214;
    goto LABEL_218;
  }
  v77 = 0;
LABEL_221:
  v11 = (*(_DWORD *)v76)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v76 + 8) + 48LL))(v76);
LABEL_223:
  v78 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v79 = (_DWORD *)v4[8];
  if ( v79 )
    ++*v79;
  v80 = (_DWORD *)v4[9];
  if ( v80 )
    ++*v80;
  v81 = v78(1, 2);
  v82 = 0;
  v83 = v74(0, v77, 1, 0, v81, 0);
  v84 = v73(1, 1, v83);
  v85 = v65(0, v142, 1, 0, v84, 0);
  v156 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v86 = v4[7];
  if ( v86 )
  {
    ++*(_DWORD *)v86;
    v82 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v144, v86, 1);
    v11 = (*(_DWORD *)v86)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v86 + 8) + 48LL))(v86);
  }
  v87 = v82;
  v88 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v89 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v90 = v153;
  if ( v153 )
    ++*v153;
  v91 = v4[5];
  v143 = v85;
  if ( !v91 )
  {
    v92 = 0;
    if ( !v90 )
      goto LABEL_244;
    v11 = (*v90)-- == 1;
    if ( v11 )
    {
LABEL_235:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v90 + 1) + 48LL))(v90);
      if ( !v91 )
        goto LABEL_244;
      goto LABEL_242;
    }
LABEL_239:
    if ( !v91 )
      goto LABEL_244;
    goto LABEL_242;
  }
  ++*(_DWORD *)v91;
  if ( v90 )
  {
    v92 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v90, v91);
    v11 = (*v90)-- == 1;
    if ( v11 )
      goto LABEL_235;
    goto LABEL_239;
  }
  v92 = 0;
LABEL_242:
  v11 = (*(_DWORD *)v91)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v91 + 8) + 48LL))(v91);
LABEL_244:
  v93 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v94 = (_DWORD *)v4[8];
  if ( v94 )
    ++*v94;
  v95 = (_DWORD *)v4[9];
  v96 = v157;
  if ( v95 )
    ++*v95;
  v97 = v93(1, 2);
  v98 = v89(0, v92, 1, 0, v97, 0);
  v99 = v88(1, 1, v98);
  v100 = v156(0, v87, 1, 0, v99, 0);
  v101 = v96(v143, v100, 7);
  v102 = v101;
  v103 = v155;
  if ( v63 && v155 && v101 )
  {
    v104 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 424))(v63, v155, v101);
    v11 = (*v63)-- == 1;
    if ( v11 )
LABEL_255:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v63 + 1) + 48LL))(v63);
  }
  else
  {
    v104 = -1;
    if ( v63 )
    {
      v11 = (*v63)-- == 1;
      if ( v11 )
        goto LABEL_255;
    }
  }
  if ( v103 )
  {
    v11 = (*v103)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v103 + 1) + 48LL))(v103);
  }
  if ( v102 )
  {
    v11 = (*(_DWORD *)v102)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v102 + 8) + 48LL))(v102);
  }
  v13 = 1;
  if ( v104 )
    goto LABEL_263;
  v105 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
  v106 = v151;
  if ( v151 )
    ++*v151;
  v107 = v4[10];
  if ( !v107 )
  {
    v108 = 0;
    if ( !v106 )
      goto LABEL_279;
    v11 = (*v106)-- == 1;
    if ( v11 )
    {
LABEL_270:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v106 + 1) + 48LL))(v106);
      if ( !v107 )
        goto LABEL_279;
      goto LABEL_277;
    }
LABEL_274:
    if ( !v107 )
      goto LABEL_279;
    goto LABEL_277;
  }
  ++*(_DWORD *)v107;
  if ( v106 )
  {
    v108 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v106, v107);
    v11 = (*v106)-- == 1;
    if ( v11 )
      goto LABEL_270;
    goto LABEL_274;
  }
  v108 = 0;
LABEL_277:
  v11 = (*(_DWORD *)v107)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v107 + 8) + 48LL))(v107);
LABEL_279:
  v6 = 0;
  v109 = v105(0, v108, 0, 0, 0, 0);
  if ( !v109 )
    goto LABEL_177;
  v11 = (*(_DWORD *)v109)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v109 + 8) + 48LL))(v109);
  v110 = v148;
  if ( v148 )
    ++*v148;
  v111 = v149;
  if ( !v149 )
  {
    v112 = 0;
    if ( !v110 )
      goto LABEL_296;
    v11 = (*v110)-- == 1;
    if ( v11 )
    {
LABEL_287:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v110 + 1) + 48LL))(v110);
      if ( !v111 )
        goto LABEL_296;
      goto LABEL_294;
    }
LABEL_291:
    if ( !v111 )
      goto LABEL_296;
    goto LABEL_294;
  }
  ++*v149;
  if ( v110 )
  {
    v112 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v110, v111);
    v11 = (*v110)-- == 1;
    if ( v11 )
      goto LABEL_287;
    goto LABEL_291;
  }
  v112 = 0;
LABEL_294:
  v11 = (*v111)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v111 + 1) + 48LL))(v111);
LABEL_296:
  v113 = v4[3];
  if ( v113 )
    ++*(_DWORD *)v113;
  v114 = v151;
  if ( v151 && (++*v151, v112) && v113 )
  {
    v115 = (*(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 424))(v112, v113, v114);
    v11 = (*(_DWORD *)v112)-- == 1;
    if ( v11 )
LABEL_305:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v112 + 8) + 48LL))(v112);
  }
  else
  {
    v115 = -1;
    if ( v112 )
    {
      v11 = (*(_DWORD *)v112)-- == 1;
      if ( v11 )
        goto LABEL_305;
    }
  }
  if ( v113 )
  {
    v11 = (*(_DWORD *)v113)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v113 + 8) + 48LL))(v113);
  }
  if ( v114 )
  {
    v11 = (*v114)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v114 + 1) + 48LL))(v114);
  }
  if ( v115 )
    goto LABEL_263;
  v116 = v148;
  if ( v148 )
    ++*v148;
  v117 = v150;
  if ( !v150 )
  {
    v118 = 0;
    if ( !v116 )
      goto LABEL_327;
    v11 = (*v116)-- == 1;
    if ( v11 )
    {
LABEL_318:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v116 + 1) + 48LL))(v116);
      if ( !v117 )
        goto LABEL_327;
      goto LABEL_325;
    }
LABEL_322:
    if ( !v117 )
      goto LABEL_327;
    goto LABEL_325;
  }
  ++*v150;
  if ( v116 )
  {
    v118 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v116, v117);
    v11 = (*v116)-- == 1;
    if ( v11 )
      goto LABEL_318;
    goto LABEL_322;
  }
  v118 = 0;
LABEL_325:
  v11 = (*v117)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v117 + 1) + 48LL))(v117);
LABEL_327:
  v119 = v4[3];
  if ( v119 )
    ++*(_DWORD *)v119;
  v120 = v152;
  if ( v152 && (++*v152, v118) && v119 )
  {
    v121 = (*(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 424))(v118, v119, v120);
    v11 = (*(_DWORD *)v118)-- == 1;
    if ( v11 )
LABEL_336:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v118 + 8) + 48LL))(v118);
  }
  else
  {
    v121 = -1;
    if ( v118 )
    {
      v11 = (*(_DWORD *)v118)-- == 1;
      if ( v11 )
        goto LABEL_336;
    }
  }
  if ( v119 )
  {
    v11 = (*(_DWORD *)v119)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v119 + 8) + 48LL))(v119);
  }
  if ( v120 )
  {
    v11 = (*v120)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v120 + 1) + 48LL))(v120);
  }
  if ( v121 )
    goto LABEL_263;
  v122 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v123 = v147;
  if ( v147 )
    ++*v147;
  v124 = v4[11];
  if ( !v124 )
  {
    v125 = 0;
    if ( !v123 )
      goto LABEL_358;
    v11 = (*v123)-- == 1;
    if ( v11 )
    {
LABEL_349:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v123 + 1) + 48LL))(v123);
      if ( !v124 )
        goto LABEL_358;
      goto LABEL_356;
    }
LABEL_353:
    if ( !v124 )
      goto LABEL_358;
    goto LABEL_356;
  }
  ++*(_DWORD *)v124;
  if ( v123 )
  {
    v125 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v123, v124);
    v11 = (*v123)-- == 1;
    if ( v11 )
      goto LABEL_349;
    goto LABEL_353;
  }
  v125 = 0;
LABEL_356:
  v11 = (*(_DWORD *)v124)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v124 + 8) + 48LL))(v124);
LABEL_358:
  v126 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v127 = v148;
  if ( v148 )
    ++*v148;
  v128 = v149;
  if ( !v149 )
  {
    v129 = 0;
    if ( !v127 )
      goto LABEL_372;
    v11 = (*v127)-- == 1;
    if ( v11 )
    {
LABEL_363:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v127 + 1) + 48LL))(v127);
      if ( !v128 )
        goto LABEL_372;
      goto LABEL_370;
    }
LABEL_367:
    if ( !v128 )
      goto LABEL_372;
    goto LABEL_370;
  }
  ++*v149;
  if ( v127 )
  {
    v129 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v127, v128);
    v11 = (*v127)-- == 1;
    if ( v11 )
      goto LABEL_363;
    goto LABEL_367;
  }
  v129 = 0;
LABEL_370:
  v11 = (*v128)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v128 + 1) + 48LL))(v128);
LABEL_372:
  v13 = 1;
  v130 = v126(1, 1, v129);
  v6 = 0;
  v131 = v122(0, v125, 1, 0, v130, 0);
  if ( !v131 )
    goto LABEL_177;
  v11 = (*(_DWORD *)v131)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v131 + 8) + 48LL))(v131);
  v132 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v133 = v147;
  if ( v147 )
    ++*v147;
  v134 = v4[11];
  if ( !v134 )
  {
    v135 = 0;
    if ( !v133 )
      goto LABEL_389;
    v11 = (*v133)-- == 1;
    if ( v11 )
    {
LABEL_380:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v133 + 1) + 48LL))(v133);
      if ( !v134 )
        goto LABEL_389;
      goto LABEL_387;
    }
LABEL_384:
    if ( !v134 )
      goto LABEL_389;
    goto LABEL_387;
  }
  ++*(_DWORD *)v134;
  if ( v133 )
  {
    v135 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v133, v134);
    v11 = (*v133)-- == 1;
    if ( v11 )
      goto LABEL_380;
    goto LABEL_384;
  }
  v135 = 0;
LABEL_387:
  v11 = (*(_DWORD *)v134)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v134 + 8) + 48LL))(v134);
LABEL_389:
  v136 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v137 = v148;
  if ( v148 )
    ++*v148;
  v138 = v150;
  if ( !v150 )
  {
    v139 = 0;
    if ( !v137 )
      goto LABEL_403;
    v11 = (*v137)-- == 1;
    if ( v11 )
    {
LABEL_394:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v137 + 1) + 48LL))(v137);
      if ( !v138 )
        goto LABEL_403;
      goto LABEL_401;
    }
LABEL_398:
    if ( !v138 )
      goto LABEL_403;
    goto LABEL_401;
  }
  ++*v150;
  if ( v137 )
  {
    v139 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v137, v138);
    v11 = (*v137)-- == 1;
    if ( v11 )
      goto LABEL_394;
    goto LABEL_398;
  }
  v139 = 0;
LABEL_401:
  v11 = (*v138)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v138 + 1) + 48LL))(v138);
LABEL_403:
  v13 = 1;
  v140 = v136(1, 1, v139);
  v6 = 0;
  v141 = v132(0, v135, 1, 0, v140, 0);
  if ( !v141 )
    goto LABEL_177;
  v11 = (*(_DWORD *)v141)-- == 1;
  if ( v11 )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v141 + 8) + 48LL))(v141);
    v6 = 0;
  }
  v13 = 0;
  v19 = v147;
  if ( !v147 )
  {
LABEL_178:
    v20 = v148;
    if ( !v148 )
      goto LABEL_181;
    goto LABEL_179;
  }
LABEL_52:
  v11 = (*v19)-- == 1;
  if ( !v11 )
    goto LABEL_178;
  (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  v20 = v148;
  if ( !v148 )
    goto LABEL_181;
LABEL_179:
  v11 = (*v20)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
LABEL_181:
  v67 = v149;
  if ( v149 )
  {
    v11 = (*v149)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v67 + 1) + 48LL))();
  }
  v68 = v150;
  if ( v150 )
  {
    v11 = (*v150)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v68 + 1) + 48LL))();
  }
  v69 = v151;
  if ( v151 )
  {
    v11 = (*v151)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v69 + 1) + 48LL))();
  }
  v70 = v152;
  if ( v152 )
  {
    v11 = (*v152)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v70 + 1) + 48LL))();
  }
  v71 = v153;
  if ( v153 && (v11 = *v153 == 1, --*v153, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
    v72 = v154;
    if ( !v154 )
    {
LABEL_197:
      if ( v13 )
        goto LABEL_198;
LABEL_203:
      if ( (*(__int64 (**)(void))(qword_180011940 + 296))() )
        (*(void (**)(void))(qword_180011940 + 288))();
      goto LABEL_205;
    }
  }
  else
  {
    v72 = v154;
    if ( !v154 )
      goto LABEL_197;
  }
  v11 = (*v72)-- == 1;
  if ( !v11 )
    goto LABEL_197;
  (*(void (**)(void))(*((_QWORD *)v72 + 1) + 48LL))();
  if ( !v13 )
    goto LABEL_203;
LABEL_198:
  if ( v13 == 1 )
  {
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_205:
  if ( v6 )
    return v6;
  v6 = *(_DWORD **)(qword_180011940 + 224);
  if ( v6 )
  {
    ++*v6;
    return v6;
  }
  return 0;
}


// 0x18000c6c0 CardMasterMergeLogic_eliminate_temp_cell_cards

void *__fastcall CardMasterMergeLogic_eliminate_temp_cell_cards(void *frame, void *args)
{
  _QWORD *v4; // rbp
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  void *result; // rax
  _DWORD *v7; // rbx
  _DWORD *v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 v11; // rbx
  __int64 v12; // rsi
  int v13; // r15d
  _DWORD *v14; // rcx
  int v15; // eax
  __int64 (__fastcall *v16)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rcx
  __int64 v17; // rsi
  __int64 v18; // r14
  __int64 v19; // rax
  __int64 (__fastcall *v20)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v21)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v22; // rdi
  __int64 (__fastcall *v23)(_DWORD *, __int64); // rax
  _DWORD *v24; // rcx
  __int64 v25; // rax
  __int64 v26; // rsi
  __int64 v27; // rbx
  __int64 v28; // rsi
  __int64 v29; // rdi
  __int64 (__fastcall *v30)(__int64, __int64); // rax
  _DWORD *v31; // r8
  _DWORD *v32; // r9
  __int64 v33; // rax
  __int64 v34; // rax
  __int64 v35; // rax
  __int64 v36; // rax
  _DWORD *v37; // r9
  __int64 v38; // rax
  int v39; // edi
  _DWORD *v40; // rcx
  __int64 (__fastcall *v41)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  _DWORD *v42; // rbx
  __int64 v43; // rsi
  __int64 v44; // rdi
  __int64 v45; // rax
  _DWORD *v46; // rbx
  _DWORD *v47; // rdi
  __int64 v48; // rsi
  __int64 v49; // rbx
  _DWORD *v50; // rdi
  int v51; // r14d
  _DWORD *v52; // rcx
  _DWORD *v53; // rcx
  _DWORD *v54; // rcx
  __int64 v55; // rax
  __int64 (__fastcall *v56)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v57; // rbx
  __int64 v58; // rdi
  __int64 v59; // r12
  __int64 (__fastcall *v60)(__int64, __int64, __int64); // rsi
  _DWORD *v61; // rbp
  _DWORD *v62; // rdi
  __int64 v63; // rbx
  __int64 v64; // rax
  __int64 v65; // rax
  _BYTE v66[8]; // [rsp+30h] [rbp-98h] BYREF
  __int64 v67; // [rsp+38h] [rbp-90h]
  _QWORD *v68; // [rsp+48h] [rbp-80h]
  _DWORD *v69; // [rsp+50h] [rbp-78h] BYREF
  _DWORD *v70; // [rsp+58h] [rbp-70h]
  _DWORD *v71; // [rsp+60h] [rbp-68h]
  _DWORD *v72; // [rsp+68h] [rbp-60h]
  __int64 (__fastcall *v73)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+78h] [rbp-50h]
  __int64 (__fastcall *v74)(_BYTE *, __int64, __int64); // [rsp+80h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v66, 0, 64);
  v67 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v68 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v66, args, 3, &v69) )
    return 0;
  v7 = v70;
  if ( v70 )
    ++*v70;
  v8 = v71;
  if ( !v71 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_16;
    v10 = (*v7)-- == 1;
    if ( v10 )
    {
LABEL_10:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
      if ( !v8 )
      {
LABEL_16:
        v11 = v4[3];
        if ( v11 )
          goto LABEL_17;
        goto LABEL_36;
      }
      goto LABEL_15;
    }
LABEL_14:
    if ( !v8 )
      goto LABEL_16;
LABEL_15:
    v10 = (*v8)-- == 1;
    if ( !v10 )
      goto LABEL_16;
    goto LABEL_35;
  }
  ++*v71;
  if ( v7 )
  {
    v9 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v7, v8);
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_10;
    goto LABEL_14;
  }
  v9 = 0;
  v10 = (*v8)-- == 1;
  if ( !v10 )
    goto LABEL_16;
LABEL_35:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
  v11 = v4[3];
  if ( v11 )
  {
LABEL_17:
    ++*(_DWORD *)v11;
    if ( !v9 )
    {
      v12 = 0;
      v10 = (*(_DWORD *)v11)-- == 1;
      if ( !v10 )
        goto LABEL_22;
      goto LABEL_40;
    }
    v12 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 392))(v9, v11);
    v10 = (*(_DWORD *)v9)-- == 1;
    if ( v10 )
      goto LABEL_19;
    goto LABEL_20;
  }
LABEL_36:
  v13 = 0;
  if ( !v9 )
    goto LABEL_131;
  v12 = 0;
  v10 = (*(_DWORD *)v9)-- == 1;
  if ( v10 )
LABEL_19:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
LABEL_20:
  if ( !v11 || (v10 = *(_DWORD *)v11 == 1, --*(_DWORD *)v11, !v10) )
  {
LABEL_22:
    v13 = 0;
    if ( !v12 )
      goto LABEL_131;
    goto LABEL_23;
  }
LABEL_40:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
  v13 = 0;
  if ( !v12 )
    goto LABEL_131;
LABEL_23:
  v14 = v72;
  v72 = (_DWORD *)v12;
  if ( v14 )
  {
    v10 = (*v14)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v14 + 1) + 48LL))();
    v12 = (__int64)v72;
    if ( !v72 )
      goto LABEL_131;
  }
  ++*(_DWORD *)v12;
  v15 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v12);
  if ( v15 < 0 )
  {
LABEL_131:
    v40 = v69;
    if ( !v69 )
      goto LABEL_134;
    goto LABEL_132;
  }
  if ( !v15 )
    goto LABEL_77;
  v10 = (*(_DWORD *)v12)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  v16 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v17 = v4[4];
  v74 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 64);
  v73 = v16;
  if ( v17 )
  {
    ++*(_DWORD *)v17;
    v18 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v66, v17, 1);
    v10 = (*(_DWORD *)v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
  }
  else
  {
    v18 = 0;
  }
  v19 = qword_180011940;
  v20 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v21 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v22 = v72;
  if ( v72 )
  {
    ++*v72;
    v19 = qword_180011940;
  }
  v23 = *(__int64 (__fastcall **)(_DWORD *, __int64))(v19 + 144);
  v24 = (_DWORD *)v4[5];
  if ( v24 )
    ++*v24;
  v25 = v23(v24, 30);
  v26 = v25;
  if ( v22 && v25 )
  {
    v27 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v22, v25);
    v10 = (*v22)-- == 1;
    if ( v10 )
LABEL_53:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v22 + 1) + 48LL))(v22);
  }
  else
  {
    v27 = 0;
    if ( v22 )
    {
      v10 = (*v22)-- == 1;
      if ( v10 )
        goto LABEL_53;
    }
  }
  if ( v26 )
  {
    v10 = (*(_DWORD *)v26)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
  }
  v28 = v4[6];
  if ( !v28 )
  {
    v29 = 0;
    if ( !v27 )
      goto LABEL_69;
    v10 = (*(_DWORD *)v27)-- == 1;
    if ( v10 )
    {
LABEL_60:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
      if ( !v28 )
        goto LABEL_69;
      goto LABEL_67;
    }
LABEL_64:
    if ( !v28 )
      goto LABEL_69;
    goto LABEL_67;
  }
  ++*(_DWORD *)v28;
  if ( v27 )
  {
    v29 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v27, v28);
    v10 = (*(_DWORD *)v27)-- == 1;
    if ( v10 )
      goto LABEL_60;
    goto LABEL_64;
  }
  v29 = 0;
LABEL_67:
  v10 = (*(_DWORD *)v28)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
LABEL_69:
  v30 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v31 = (_DWORD *)v4[7];
  if ( v31 )
    ++*v31;
  v32 = (_DWORD *)v4[8];
  if ( v32 )
    ++*v32;
  v33 = v30(1, 2);
  v13 = 0;
  v34 = v21(0, v29, 1, 0, v33, 0);
  v35 = v20(1, 1, v34);
  v36 = v73(0, v18, 1, 0, v35, 0);
  v37 = (_DWORD *)v4[8];
  if ( v37 )
    ++*v37;
  v38 = v74(v66, 4, v36);
  if ( !v38 )
    goto LABEL_131;
  v12 = v38;
  if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v38) < 0 )
    goto LABEL_131;
LABEL_77:
  v39 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v12);
  v10 = (*(_DWORD *)v12)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  v13 = 0;
  if ( v39 == -1 )
    goto LABEL_131;
  if ( !v39 )
    goto LABEL_81;
  v41 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
  v42 = v72;
  if ( v72 )
    ++*v72;
  v43 = v4[9];
  if ( !v43 )
  {
    v44 = 0;
    if ( !v42 )
      goto LABEL_97;
    v10 = (*v42)-- == 1;
    if ( v10 )
    {
LABEL_88:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v42 + 1) + 48LL))(v42);
      if ( !v43 )
        goto LABEL_97;
      goto LABEL_95;
    }
LABEL_92:
    if ( !v43 )
      goto LABEL_97;
    goto LABEL_95;
  }
  ++*(_DWORD *)v43;
  if ( v42 )
  {
    v44 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v42, v43);
    v10 = (*v42)-- == 1;
    if ( v10 )
      goto LABEL_88;
    goto LABEL_92;
  }
  v44 = 0;
LABEL_95:
  v10 = (*(_DWORD *)v43)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v43 + 8) + 48LL))(v43);
LABEL_97:
  v13 = 0;
  v45 = v41(0, v44, 0, 0, 0, 0);
  if ( !v45 )
    goto LABEL_131;
  v10 = (*(_DWORD *)v45)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
  v46 = v70;
  if ( v70 )
    ++*v70;
  v47 = v71;
  if ( !v71 )
  {
    v48 = 0;
    if ( !v46 )
      goto LABEL_114;
    v10 = (*v46)-- == 1;
    if ( v10 )
    {
LABEL_105:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v46 + 1) + 48LL))(v46);
      if ( !v47 )
        goto LABEL_114;
      goto LABEL_112;
    }
LABEL_109:
    if ( !v47 )
      goto LABEL_114;
    goto LABEL_112;
  }
  ++*v71;
  if ( v46 )
  {
    v48 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v46, v47);
    v10 = (*v46)-- == 1;
    if ( v10 )
      goto LABEL_105;
    goto LABEL_109;
  }
  v48 = 0;
LABEL_112:
  v10 = (*v47)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v47 + 1) + 48LL))(v47);
LABEL_114:
  v49 = v4[3];
  if ( v49 )
    ++*(_DWORD *)v49;
  v50 = v72;
  if ( v72 && (++*v72, v48) && v49 )
  {
    v51 = (*(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 424))(v48, v49, v50);
    v10 = (*(_DWORD *)v48)-- == 1;
    if ( v10 )
LABEL_123:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v48 + 8) + 48LL))(v48);
  }
  else
  {
    v51 = -1;
    if ( v48 )
    {
      v10 = (*(_DWORD *)v48)-- == 1;
      if ( v10 )
        goto LABEL_123;
    }
  }
  if ( v49 )
  {
    v10 = (*(_DWORD *)v49)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
  }
  if ( v50 )
  {
    v10 = (*v50)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v50 + 1) + 48LL))(v50);
  }
  if ( v51 )
    goto LABEL_131;
  v56 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v57 = v69;
  if ( v69 )
    ++*v69;
  v58 = v4[10];
  if ( !v58 )
  {
    v59 = 0;
    if ( !v57 )
      goto LABEL_164;
    v10 = (*v57)-- == 1;
    if ( v10 )
    {
LABEL_155:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v57 + 1) + 48LL))(v57);
      if ( !v58 )
        goto LABEL_164;
      goto LABEL_162;
    }
LABEL_159:
    if ( !v58 )
      goto LABEL_164;
    goto LABEL_162;
  }
  ++*(_DWORD *)v58;
  if ( v57 )
  {
    v59 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v57, v58);
    v10 = (*v57)-- == 1;
    if ( v10 )
      goto LABEL_155;
    goto LABEL_159;
  }
  v59 = 0;
LABEL_162:
  v10 = (*(_DWORD *)v58)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
LABEL_164:
  v60 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v61 = v70;
  if ( v70 )
    ++*v70;
  v62 = v71;
  if ( !v71 )
  {
    v63 = 0;
    if ( !v61 )
      goto LABEL_178;
    v10 = (*v61)-- == 1;
    if ( v10 )
    {
LABEL_169:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v61 + 1) + 48LL))(v61);
      if ( !v62 )
        goto LABEL_178;
      goto LABEL_176;
    }
LABEL_173:
    if ( !v62 )
      goto LABEL_178;
    goto LABEL_176;
  }
  ++*v71;
  if ( v61 )
  {
    v63 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_180011940 + 392))(v61, v62);
    v10 = (*v61)-- == 1;
    if ( v10 )
      goto LABEL_169;
    goto LABEL_173;
  }
  v63 = 0;
LABEL_176:
  v10 = (*v62)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v62 + 1) + 48LL))(v62);
LABEL_178:
  v64 = v60(1, 1, v63);
  v13 = 0;
  v65 = v56(0, v59, 1, 0, v64, 0);
  if ( !v65 )
    goto LABEL_131;
  v10 = (*(_DWORD *)v65)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v65 + 8) + 48LL))(v65);
LABEL_81:
  v13 = -1;
  v40 = v69;
  if ( !v69 )
    goto LABEL_134;
LABEL_132:
  v10 = (*v40)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v40 + 1) + 48LL))();
LABEL_134:
  v52 = v70;
  if ( v70 )
  {
    v10 = (*v70)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v52 + 1) + 48LL))();
  }
  v53 = v71;
  if ( v71 && (v10 = *v71 == 1, --*v71, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v53 + 1) + 48LL))();
    v54 = v72;
    if ( !v72 )
    {
LABEL_141:
      v55 = qword_180011940;
      if ( v13 )
        goto LABEL_142;
LABEL_149:
      (*(void (__fastcall **)(__int64))(v55 + 56))(1);
      return 0;
    }
  }
  else
  {
    v54 = v72;
    if ( !v72 )
      goto LABEL_141;
  }
  v10 = (*v54)-- == 1;
  if ( !v10 )
    goto LABEL_141;
  (*(void (**)(void))(*((_QWORD *)v54 + 1) + 48LL))();
  v55 = qword_180011940;
  if ( !v13 )
    goto LABEL_149;
LABEL_142:
  if ( (*(__int64 (**)(void))(v55 + 296))() )
    (*(void (**)(void))(qword_180011940 + 288))();
  result = *(void **)(qword_180011940 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}


// 0x18000cef0 CardMasterMergeLogic_get_adjacent_cell_datas

void *__fastcall CardMasterMergeLogic_get_adjacent_cell_datas(void *frame, void *args)
{
  _QWORD *v4; // r13
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  __int64 v7; // rax
  _DWORD *v8; // rcx
  bool v9; // zf
  __int64 (__fastcall *v10)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v11; // rsi
  __int64 v12; // r14
  __int64 (__fastcall *v13)(__int64, __int64, __int64); // rbp
  __int64 (__fastcall *v14)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v15; // rdi
  __int64 v16; // rsi
  __int64 v17; // rbx
  __int64 (__fastcall *v18)(__int64, __int64); // rax
  _DWORD *v19; // r8
  _DWORD *v20; // r9
  int v21; // edi
  __int64 v22; // rax
  __int64 v23; // rax
  __int64 v24; // rax
  __int64 v25; // rax
  _DWORD *v26; // rcx
  _DWORD *v27; // rsi
  int v28; // edi
  __int64 (__fastcall *v29)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v30; // rsi
  __int64 v31; // rbx
  __int64 v32; // rdi
  __int64 (__fastcall *v33)(__int64, __int64); // rax
  __int64 v34; // rax
  __int64 v35; // rax
  _DWORD *v36; // rcx
  __int64 (__fastcall *v37)(_BYTE *, __int64); // rax
  _DWORD *v38; // r9
  __int64 v39; // rax
  __int64 v40; // rsi
  int v41; // eax
  int v42; // edi
  __int64 (__fastcall *v43)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v44; // rbx
  __int64 v45; // rsi
  __int64 v46; // rdi
  __int64 (__fastcall *v47)(_BYTE *, __int64, _DWORD *, __int64); // rbp
  _DWORD *v48; // rsi
  _DWORD *v49; // rbx
  __int64 v50; // rdi
  __int64 v51; // r14
  _DWORD *v52; // rcx
  __int64 v53; // rax
  int v54; // eax
  __int64 (__fastcall *v55)(_BYTE *, __int64); // rax
  _DWORD *v56; // r9
  __int64 v57; // rax
  __int64 (__fastcall *v58)(__int64, __int64); // rax
  __int64 v59; // rax
  __int64 v60; // rax
  __int64 v61; // rdi
  __int64 v62; // rax
  __int64 v63; // r15
  _DWORD *v64; // rcx
  _DWORD *v65; // rcx
  _DWORD *v66; // rcx
  _DWORD *v67; // rcx
  _DWORD *v68; // rcx
  _DWORD *v69; // rcx
  _DWORD *v70; // rcx
  _DWORD *v71; // rcx
  _DWORD *v73; // rax
  _DWORD *v74; // rcx
  __int64 (__fastcall *v75)(_BYTE *, __int64, _DWORD *); // rbp
  _DWORD *v76; // r9
  _BOOL8 v77; // r14
  __int64 v78; // rax
  __int64 v79; // rsi
  int v80; // eax
  __int64 (__fastcall *v81)(_BYTE *, __int64, _DWORD *, __int64); // rbp
  _DWORD *v82; // rbx
  _DWORD *v83; // rsi
  __int64 v84; // rdi
  __int64 v85; // r12
  __int64 v86; // rax
  int v87; // edi
  __int64 (__fastcall *v88)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v89; // rsi
  __int64 v90; // rdi
  __int64 v91; // rbx
  __int64 (__fastcall *v92)(__int64, __int64); // rax
  __int64 v93; // rax
  __int64 v94; // rax
  _DWORD *v95; // rcx
  __int64 (__fastcall *v96)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v97; // rsi
  __int64 v98; // rdi
  __int64 v99; // rbx
  __int64 (__fastcall *v100)(__int64, __int64); // rax
  __int64 v101; // rax
  __int64 v102; // rax
  __int64 v103; // rsi
  int v104; // edi
  __int64 v105; // rsi
  __int64 v106; // rax
  _DWORD *v107; // rbx
  __int64 (__fastcall *v108)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v109; // rdi
  __int64 v110; // rsi
  __int64 v111; // r12
  __int64 (__fastcall *v112)(__int64, __int64); // rax
  __int64 v113; // rax
  __int64 v114; // rax
  __int64 v115; // rax
  __int64 v116; // rsi
  int v117; // edi
  __int64 (__fastcall *v118)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v119; // rbx
  __int64 v120; // rsi
  __int64 v121; // rdi
  __int64 (__fastcall *v122)(__int64, __int64); // rax
  __int64 v123; // rax
  __int64 v124; // rax
  __int64 (__fastcall *v125)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // r15
  _DWORD *v126; // rbx
  __int64 v127; // rsi
  __int64 v128; // rdi
  __int64 v129; // rcx
  __int64 (__fastcall *v130)(__int64, __int64, _DWORD *, __int64); // rbp
  _DWORD *v131; // rbx
  __int64 (__fastcall *v132)(__int64, _QWORD, __int64); // rax
  _DWORD *v133; // r9
  __int64 v134; // rcx
  __int64 v135; // r8
  _DWORD *v136; // rdx
  _DWORD *v137; // rsi
  __int64 v138; // rax
  __int64 v139; // rax
  __int64 v140; // rdx
  __int64 v141; // rax
  _BYTE v142[8]; // [rsp+40h] [rbp-B8h] BYREF
  __int64 v143; // [rsp+48h] [rbp-B0h]
  _QWORD *v144; // [rsp+58h] [rbp-A0h]
  _DWORD *v145; // [rsp+60h] [rbp-98h] BYREF
  _DWORD *v146; // [rsp+68h] [rbp-90h]
  _DWORD *v147; // [rsp+70h] [rbp-88h]
  _DWORD *v148; // [rsp+78h] [rbp-80h]
  _DWORD *v149; // [rsp+80h] [rbp-78h]
  _DWORD *v150; // [rsp+88h] [rbp-70h]
  _DWORD *v151; // [rsp+90h] [rbp-68h]
  _DWORD *v152; // [rsp+98h] [rbp-60h]
  _DWORD *v153; // [rsp+A0h] [rbp-58h]
  __int64 (__fastcall *v154)(_BYTE *, __int64, _DWORD *, __int64); // [rsp+B0h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v142, 0, 104);
  v143 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v144 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v142, args, 4, &v145) )
    return 0;
  v6 = 0;
  v7 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
  if ( !v7 )
  {
LABEL_123:
    v21 = 1;
    v52 = v145;
    if ( !v145 )
      goto LABEL_129;
    goto LABEL_124;
  }
  v8 = v149;
  v149 = (_DWORD *)v7;
  if ( v8 )
  {
    v9 = (*v8)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v8 + 1) + 48LL))();
  }
  v10 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v11 = v4[3];
  if ( v11 )
  {
    ++*(_DWORD *)v11;
    v12 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v142, v11, 1);
    v9 = (*(_DWORD *)v11)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
  }
  else
  {
    v12 = 0;
  }
  v13 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
  v14 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v15 = v147;
  if ( v147 )
    ++*v147;
  v16 = v4[4];
  if ( !v16 )
  {
    v17 = 0;
    if ( !v15 )
      goto LABEL_23;
    v9 = (*v15)-- == 1;
    if ( v9 )
      goto LABEL_17;
LABEL_21:
    if ( !v16 )
      goto LABEL_23;
LABEL_22:
    v9 = (*(_DWORD *)v16)-- == 1;
    if ( !v9 )
      goto LABEL_23;
LABEL_44:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
    goto LABEL_23;
  }
  ++*(_DWORD *)v16;
  if ( !v15 )
  {
    v17 = 0;
    v9 = (*(_DWORD *)v16)-- == 1;
    if ( !v9 )
      goto LABEL_23;
    goto LABEL_44;
  }
  v17 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v15, v16);
  v9 = (*v15)-- == 1;
  if ( !v9 )
    goto LABEL_21;
LABEL_17:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v15 + 1) + 48LL))(v15);
  if ( v16 )
    goto LABEL_22;
LABEL_23:
  v18 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v19 = (_DWORD *)v4[5];
  if ( v19 )
    ++*v19;
  v20 = (_DWORD *)v4[6];
  if ( v20 )
    ++*v20;
  v21 = 1;
  v22 = v18(1, 2);
  v6 = 0;
  v23 = v14(0, v17, 1, 0, v22, 0);
  v24 = v13(1, 1, v23);
  v25 = v10(0, v12, 1, 0, v24, 0);
  if ( !v25 )
    goto LABEL_128;
  v26 = v150;
  v150 = (_DWORD *)v25;
  if ( v26 )
  {
    v9 = (*v26)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v26 + 1) + 48LL))();
  }
  v27 = v148;
  if ( !v148 )
    goto LABEL_291;
  ++*v148;
  v28 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v27);
  v9 = (*v27)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v27 + 1) + 48LL))(v27);
  if ( v28 == -1 )
  {
LABEL_127:
    v6 = 0;
    v21 = 1;
    goto LABEL_128;
  }
  v29 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v30 = v145;
  if ( v145 )
    ++*v145;
  if ( v28 )
  {
    v31 = v4[7];
    if ( v31 )
    {
      ++*(_DWORD *)v31;
      if ( v30 )
        goto LABEL_40;
      goto LABEL_47;
    }
  }
  else
  {
    v31 = v4[8];
    if ( v31 )
    {
      ++*(_DWORD *)v31;
      if ( v30 )
      {
LABEL_40:
        v32 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v30, v31);
        v9 = (*v30)-- == 1;
        if ( v9 )
          goto LABEL_41;
LABEL_51:
        if ( !v31 )
          goto LABEL_54;
LABEL_52:
        v9 = (*(_DWORD *)v31)-- == 1;
        if ( !v9 )
          goto LABEL_54;
        goto LABEL_53;
      }
LABEL_47:
      v32 = 0;
      v9 = (*(_DWORD *)v31)-- == 1;
      if ( !v9 )
        goto LABEL_54;
LABEL_53:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v31 + 8) + 48LL))(v31);
      goto LABEL_54;
    }
  }
  v32 = 0;
  if ( !v30 )
    goto LABEL_54;
  v9 = (*v30)-- == 1;
  if ( !v9 )
    goto LABEL_51;
LABEL_41:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v30 + 1) + 48LL))(v30);
  if ( v31 )
    goto LABEL_52;
LABEL_54:
  v33 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v147 )
    ++*v147;
  v34 = v33(1, 1);
  v35 = v29(0, v32, 1, 0, v34, 0);
  v21 = 1;
  if ( !v35 )
    goto LABEL_291;
  v36 = v151;
  v151 = (_DWORD *)v35;
  if ( v36 )
  {
    v9 = (*v36)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v36 + 1) + 48LL))();
  }
  v37 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180011940 + 64);
  if ( v150 )
    ++*v150;
  v38 = (_DWORD *)v4[6];
  if ( v38 )
    ++*v38;
  v21 = 1;
  v39 = v37(v142, 1);
  if ( !v39 )
    goto LABEL_291;
  v40 = v39;
  v41 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v39);
  if ( v41 < 0 )
    goto LABEL_291;
  if ( v41 )
    goto LABEL_67;
  v9 = (*(_DWORD *)v40)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
  v47 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
  v48 = v150;
  if ( v150 )
    ++*v150;
  v49 = v145;
  if ( v145 )
    ++*v145;
  v50 = v4[9];
  if ( v50 )
  {
    ++*(_DWORD *)v50;
    if ( !v49 )
    {
      v51 = 0;
      goto LABEL_100;
    }
    v51 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v49, v50);
    v9 = (*v49)-- == 1;
    if ( v9 )
      goto LABEL_87;
    goto LABEL_93;
  }
  v51 = 0;
  if ( v49 )
  {
    v9 = (*v49)-- == 1;
    if ( v9 )
    {
LABEL_87:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v49 + 1) + 48LL))(v49);
      if ( !v50 )
        goto LABEL_102;
LABEL_100:
      v9 = (*(_DWORD *)v50)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v50 + 8) + 48LL))(v50);
      goto LABEL_102;
    }
LABEL_93:
    if ( !v50 )
      goto LABEL_102;
    goto LABEL_100;
  }
LABEL_102:
  v53 = v47(v142, 4, v48, v51);
  if ( !v53 )
    goto LABEL_127;
  v40 = v53;
  v54 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v53);
  v21 = 1;
  if ( v54 < 0 )
    goto LABEL_291;
  if ( !v54 )
  {
    v9 = (*(_DWORD *)v40)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
    v55 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180011940 + 64);
    if ( v151 )
      ++*v151;
    v56 = (_DWORD *)v4[6];
    if ( v56 )
      ++*v56;
    v57 = v55(v142, 1);
    if ( !v57 )
      goto LABEL_127;
    v40 = v57;
    if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v57) < 0 )
      goto LABEL_127;
  }
LABEL_67:
  v42 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v40);
  v9 = (*(_DWORD *)v40)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
  if ( v42 == -1 )
    goto LABEL_127;
  if ( v42 )
  {
    v6 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    v21 = 2 - (v6 == 0);
    v52 = v145;
    if ( !v145 )
      goto LABEL_129;
    goto LABEL_124;
  }
  v43 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v44 = v145;
  if ( v145 )
    ++*v145;
  v45 = v4[10];
  if ( !v45 )
  {
    v46 = 0;
    if ( !v44 )
      goto LABEL_117;
    v9 = (*v44)-- == 1;
    if ( v9 )
    {
LABEL_76:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v44 + 1) + 48LL))(v44);
      if ( !v45 )
        goto LABEL_117;
      goto LABEL_115;
    }
LABEL_97:
    if ( !v45 )
      goto LABEL_117;
    goto LABEL_115;
  }
  ++*(_DWORD *)v45;
  if ( v44 )
  {
    v46 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v44, v45);
    v9 = (*v44)-- == 1;
    if ( v9 )
      goto LABEL_76;
    goto LABEL_97;
  }
  v46 = 0;
LABEL_115:
  v9 = (*(_DWORD *)v45)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
LABEL_117:
  v58 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v150 )
    ++*v150;
  v59 = v58(1, 1);
  v6 = 0;
  v60 = v43(0, v46, 1, 0, v59, 0);
  if ( !v60 )
    goto LABEL_123;
  v61 = v60;
  v62 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v60);
  if ( !v62 )
    goto LABEL_127;
  v63 = v62;
  v9 = (*(_DWORD *)v61)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
  while ( 1 )
  {
    v73 = (_DWORD *)(*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v63);
    if ( !v73 )
      break;
    v74 = v152;
    v152 = v73;
    if ( v74 )
    {
      v9 = (*v74)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v74 + 1) + 48LL))();
      v73 = v152;
      v75 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *))(qword_180011940 + 64);
      if ( !v152 )
      {
        v73 = 0;
        v76 = (_DWORD *)v4[6];
        if ( !v76 )
          goto LABEL_172;
LABEL_171:
        ++*v76;
        goto LABEL_172;
      }
    }
    else
    {
      v75 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *))(qword_180011940 + 64);
    }
    ++*v73;
    v76 = (_DWORD *)v4[6];
    if ( v76 )
      goto LABEL_171;
LABEL_172:
    LODWORD(v77) = 1;
    v78 = v75(v142, 1, v73);
    if ( !v78 )
      goto LABEL_288;
    v79 = v78;
    v80 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v78);
    if ( v80 < 0 )
      goto LABEL_288;
    if ( !v80 )
    {
      v9 = (*(_DWORD *)v79)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v79 + 8) + 48LL))(v79);
      v81 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
      v82 = v152;
      if ( v152 )
        ++*v152;
      v83 = v145;
      if ( v145 )
        ++*v145;
      v84 = v4[9];
      if ( v84 )
      {
        ++*(_DWORD *)v84;
        if ( v83 )
        {
          v85 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v83, v84);
          v9 = (*v83)-- == 1;
          if ( v9 )
            goto LABEL_184;
LABEL_188:
          if ( !v84 )
            goto LABEL_193;
        }
        else
        {
          v85 = 0;
        }
      }
      else
      {
        v85 = 0;
        if ( !v83 )
          goto LABEL_193;
        v9 = (*v83)-- == 1;
        if ( !v9 )
          goto LABEL_188;
LABEL_184:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v83 + 1) + 48LL))(v83);
        if ( !v84 )
        {
LABEL_193:
          v86 = v81(v142, 4, v82, v85);
          if ( !v86 )
            goto LABEL_288;
          v79 = v86;
          if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v86) < 0 )
            goto LABEL_288;
          goto LABEL_195;
        }
      }
      v9 = (*(_DWORD *)v84)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v84 + 8) + 48LL))(v84);
      goto LABEL_193;
    }
LABEL_195:
    v87 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v79);
    v9 = (*(_DWORD *)v79)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v79 + 8) + 48LL))(v79);
    if ( v87 )
      goto LABEL_161;
    v88 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v89 = v146;
    if ( v146 )
      ++*v146;
    v90 = v4[4];
    if ( !v90 )
    {
      v91 = 0;
      if ( !v89 )
        goto LABEL_212;
      v9 = (*v89)-- == 1;
      if ( !v9 )
      {
LABEL_207:
        if ( !v90 )
          goto LABEL_212;
        goto LABEL_210;
      }
      goto LABEL_203;
    }
    ++*(_DWORD *)v90;
    if ( v89 )
    {
      v91 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v89, v90);
      v9 = (*v89)-- == 1;
      if ( !v9 )
        goto LABEL_207;
LABEL_203:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v89 + 1) + 48LL))(v89);
      if ( !v90 )
        goto LABEL_212;
      goto LABEL_210;
    }
    v91 = 0;
LABEL_210:
    v9 = (*(_DWORD *)v90)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v90 + 8) + 48LL))(v90);
LABEL_212:
    v92 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v152 )
      ++*v152;
    LODWORD(v77) = 1;
    v93 = v92(1, 1);
    v94 = v88(0, v91, 1, 0, v93, 0);
    if ( !v94 )
      goto LABEL_288;
    v95 = v153;
    v153 = (_DWORD *)v94;
    if ( v95 )
    {
      v9 = (*v95)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v95 + 1) + 48LL))();
    }
    v96 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v97 = v145;
    if ( v145 )
      ++*v145;
    v98 = v4[11];
    if ( v98 )
    {
      ++*(_DWORD *)v98;
      if ( !v97 )
      {
        v99 = 0;
LABEL_230:
        v9 = (*(_DWORD *)v98)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v98 + 8) + 48LL))(v98);
        goto LABEL_232;
      }
      v99 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v97, v98);
      v9 = (*v97)-- == 1;
      if ( v9 )
        goto LABEL_223;
    }
    else
    {
      v99 = 0;
      if ( !v97 )
        goto LABEL_232;
      v9 = (*v97)-- == 1;
      if ( v9 )
      {
LABEL_223:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v97 + 1) + 48LL))(v97);
        if ( v98 )
          goto LABEL_230;
        goto LABEL_232;
      }
    }
    if ( v98 )
      goto LABEL_230;
LABEL_232:
    v100 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    if ( v153 )
      ++*v153;
    LODWORD(v77) = 1;
    v101 = v100(1, 1);
    v102 = v96(0, v99, 1, 0, v101, 0);
    if ( !v102 )
      goto LABEL_288;
    v103 = v102;
    v104 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v102);
    v9 = (*(_DWORD *)v103)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v103 + 8) + 48LL))(v103);
    if ( v104 < 0 )
      goto LABEL_288;
    if ( v104 )
    {
      v105 = *(_QWORD *)(qword_180011940 + 240);
      if ( !v105 )
        goto LABEL_288;
    }
    else
    {
      v105 = *(_QWORD *)(qword_180011940 + 232);
      if ( !v105 )
        goto LABEL_288;
    }
    ++*(_DWORD *)v105;
    v87 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v105);
    v9 = (*(_DWORD *)v105)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v105 + 8) + 48LL))(v105);
    if ( v87 )
    {
LABEL_161:
      if ( v87 == -1 )
        goto LABEL_288;
    }
    else
    {
      v106 = qword_180011940;
      v154 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *, __int64))(qword_180011940 + 64);
      v107 = v151;
      if ( v151 )
      {
        ++*v151;
        v106 = qword_180011940;
      }
      v108 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v106 + 48);
      v109 = v145;
      if ( v145 )
        ++*v145;
      v110 = v4[8];
      if ( v110 )
      {
        ++*(_DWORD *)v110;
        if ( !v109 )
        {
          v111 = 0;
LABEL_259:
          v9 = (*(_DWORD *)v110)-- == 1;
          if ( v9 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v110 + 8) + 48LL))(v110);
          goto LABEL_261;
        }
        v111 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v109, v110);
        v9 = (*v109)-- == 1;
        if ( v9 )
          goto LABEL_252;
      }
      else
      {
        v111 = 0;
        if ( !v109 )
          goto LABEL_261;
        v9 = (*v109)-- == 1;
        if ( v9 )
        {
LABEL_252:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v109 + 1) + 48LL))(v109);
          if ( v110 )
            goto LABEL_259;
          goto LABEL_261;
        }
      }
      if ( v110 )
        goto LABEL_259;
LABEL_261:
      v112 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
      if ( v153 )
        ++*v153;
      LODWORD(v77) = 1;
      v113 = v112(1, 1);
      v114 = v108(0, v111, 1, 0, v113, 0);
      v115 = v154(v142, 2, v107, v114);
      if ( !v115 )
        goto LABEL_288;
      v116 = v115;
      v117 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v115);
      v9 = (*(_DWORD *)v116)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v116 + 8) + 48LL))(v116);
      if ( v117 )
      {
        if ( v117 == -1 )
          goto LABEL_288;
        v118 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v119 = v149;
        if ( v149 )
          ++*v149;
        v120 = v4[12];
        if ( !v120 )
        {
          v121 = 0;
          if ( !v119 )
            goto LABEL_282;
          v9 = (*v119)-- == 1;
          if ( !v9 )
          {
LABEL_277:
            if ( !v120 )
              goto LABEL_282;
            goto LABEL_280;
          }
          goto LABEL_273;
        }
        ++*(_DWORD *)v120;
        if ( v119 )
        {
          v121 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v119, v120);
          v9 = (*v119)-- == 1;
          if ( !v9 )
            goto LABEL_277;
LABEL_273:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v119 + 1) + 48LL))(v119);
          if ( !v120 )
            goto LABEL_282;
          goto LABEL_280;
        }
        v121 = 0;
LABEL_280:
        v9 = (*(_DWORD *)v120)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v120 + 8) + 48LL))(v120);
LABEL_282:
        v122 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
        if ( v153 )
          ++*v153;
        LODWORD(v77) = 1;
        v123 = v122(1, 1);
        v124 = v118(0, v121, 1, 0, v123, 0);
        if ( !v124 )
          goto LABEL_288;
        v9 = (*(_DWORD *)v124)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v124 + 8) + 48LL))(v124);
      }
    }
  }
  v77 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
LABEL_288:
  v9 = (*(_DWORD *)v63)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
  v21 = 1;
  if ( !v77 )
  {
    v125 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_180011940 + 48);
    v126 = v149;
    if ( v149 )
      ++*v149;
    v127 = v4[13];
    if ( v127 )
    {
      ++*(_DWORD *)v127;
      if ( !v126 )
      {
        v128 = 0;
LABEL_305:
        v9 = (*(_DWORD *)v127)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v127 + 8) + 48LL))(v127);
LABEL_307:
        v129 = qword_180011940;
        v130 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_180011940 + 40);
        v131 = (_DWORD *)v4[14];
        if ( v131 )
        {
          ++*v131;
          v129 = qword_180011940;
        }
        v132 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64))(v129 + 160);
        v133 = *(_DWORD **)(v129 + 224);
        v134 = v4[15];
        v135 = v143;
        if ( v133 )
        {
          ++*v133;
          v136 = *(_DWORD **)(qword_180011940 + 224);
          if ( v136 )
          {
            ++*v136;
            v137 = *(_DWORD **)(qword_180011940 + 224);
            if ( v137 )
              ++*v137;
          }
        }
        v6 = 0;
        v138 = v132(v134, 0, v135);
        v139 = v130(3, 1, v131, v138);
        v140 = v128;
        v21 = 1;
        v141 = v125(0, v140, 0, 1, 0, v139);
        if ( v141 )
        {
          v9 = (*(_DWORD *)v141)-- == 1;
          if ( v9 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v141 + 8) + 48LL))(v141);
          v6 = v149;
          if ( v149 )
            ++*v149;
          v21 = 2;
          if ( !v6 )
            v21 = 1;
          v52 = v145;
          if ( v145 )
            goto LABEL_124;
LABEL_129:
          v64 = v146;
          if ( !v146 )
            goto LABEL_132;
LABEL_130:
          v9 = (*v64)-- == 1;
          if ( v9 )
            (*(void (**)(void))(*((_QWORD *)v64 + 1) + 48LL))();
          goto LABEL_132;
        }
LABEL_128:
        v52 = v145;
        if ( !v145 )
          goto LABEL_129;
        goto LABEL_124;
      }
      v128 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v126, v127);
      v9 = (*v126)-- == 1;
      if ( v9 )
      {
LABEL_298:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v126 + 1) + 48LL))(v126);
        if ( !v127 )
          goto LABEL_307;
        goto LABEL_305;
      }
    }
    else
    {
      v128 = 0;
      if ( !v126 )
        goto LABEL_307;
      v9 = (*v126)-- == 1;
      if ( v9 )
        goto LABEL_298;
    }
    if ( !v127 )
      goto LABEL_307;
    goto LABEL_305;
  }
LABEL_291:
  v6 = 0;
  v52 = v145;
  if ( !v145 )
    goto LABEL_129;
LABEL_124:
  v9 = (*v52)-- == 1;
  if ( !v9 )
    goto LABEL_129;
  (*(void (**)(void))(*((_QWORD *)v52 + 1) + 48LL))();
  v64 = v146;
  if ( v146 )
    goto LABEL_130;
LABEL_132:
  v65 = v147;
  if ( v147 )
  {
    v9 = (*v147)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v65 + 1) + 48LL))();
  }
  v66 = v148;
  if ( v148 )
  {
    v9 = (*v148)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v66 + 1) + 48LL))();
  }
  v67 = v149;
  if ( v149 )
  {
    v9 = (*v149)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v67 + 1) + 48LL))();
  }
  v68 = v150;
  if ( v150 )
  {
    v9 = (*v150)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v68 + 1) + 48LL))();
  }
  v69 = v151;
  if ( v151 )
  {
    v9 = (*v151)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v69 + 1) + 48LL))();
  }
  v70 = v152;
  if ( v152 )
  {
    v9 = (*v152)-- == 1;
    if ( v9 )
    {
      (*(void (**)(void))(*((_QWORD *)v70 + 1) + 48LL))();
      v71 = v153;
      if ( !v153 )
        goto LABEL_151;
LABEL_150:
      v9 = (*v71)-- == 1;
      if ( !v9 )
        goto LABEL_151;
      (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
      if ( v21 != 1 )
        goto LABEL_158;
LABEL_152:
      (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
      return 0;
    }
  }
  v71 = v153;
  if ( v153 )
    goto LABEL_150;
LABEL_151:
  if ( v21 == 1 )
    goto LABEL_152;
LABEL_158:
  if ( !v6 )
  {
    v6 = *(_DWORD **)(qword_180011940 + 224);
    if ( v6 )
    {
      ++*v6;
      return v6;
    }
    return 0;
  }
  return v6;
}


// 0x18000df00 CardMasterMergeLogic_get_cell_card_top_color

void *__fastcall CardMasterMergeLogic_get_cell_card_top_color(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, __int64 *); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  _DWORD *v12; // r8
  int v13; // ebx
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  _DWORD *v17; // rdi
  int v18; // eax
  _DWORD *v19; // rcx
  int v20; // esi
  __int64 v21; // rsi
  __int64 v22; // rax
  int v23; // edi
  __int64 (__fastcall *v24)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v25; // rsi
  __int64 v26; // r14
  __int64 v27; // rcx
  _DWORD *v28; // rcx
  bool v29; // cf
  __int64 v30; // rax
  __int64 (__fastcall *v31)(__int64, __int64, _DWORD *); // r13
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v33; // rdi
  __int64 (__fastcall *v34)(_DWORD *, __int64); // rax
  _DWORD *v35; // rcx
  __int64 v36; // rax
  __int64 v37; // rsi
  __int64 v38; // rbx
  __int64 v39; // rsi
  __int64 v40; // rdi
  __int64 (__fastcall *v41)(__int64, __int64); // rax
  _DWORD *v42; // r8
  _DWORD *v43; // r9
  __int64 v44; // rax
  _DWORD *v45; // rsi
  __int64 v46; // rax
  __int64 v47; // rdi
  int v48; // eax
  _DWORD *v49; // rdi
  __int64 v50; // rax
  _DWORD *v51; // rcx
  _BYTE v53[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v54; // [rsp+38h] [rbp-70h]
  _QWORD *v55; // [rsp+48h] [rbp-60h]
  __int64 v56; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v57; // [rsp+58h] [rbp-50h]
  _DWORD *v58; // [rsp+60h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v53, 0, 56);
  v54 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v55 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v53, args, 2, &v56) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v57;
  if ( v57 )
    ++*v57;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
LABEL_31:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
    goto LABEL_31;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v10 = (*v7)-- == 1;
  if ( !v10 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v12 = (_DWORD *)v4[4];
  if ( v12 )
    ++*v12;
  v13 = 1;
  v14 = v11(1, 1);
  v15 = 0;
  v16 = v6(0, v9, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_96;
  v17 = (_DWORD *)v16;
  v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
  if ( v18 < 0 )
    goto LABEL_45;
  if ( !v18 )
  {
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
    v15 = 0;
    v22 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( v22 )
    {
      v17 = (_DWORD *)v22;
      if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v22) < 0 )
        goto LABEL_45;
      goto LABEL_20;
    }
LABEL_96:
    v27 = v56;
    if ( !v56 )
      goto LABEL_97;
    goto LABEL_46;
  }
LABEL_20:
  v19 = v58;
  v58 = v17;
  if ( !v19 )
    goto LABEL_26;
  v10 = (*v19)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  v17 = v58;
  if ( v58 )
  {
LABEL_26:
    ++*v17;
    v20 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v17);
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
    if ( v20 >= 0 )
    {
      if ( v20 )
      {
        v21 = *(_QWORD *)(qword_180011940 + 240);
        if ( !v21 )
          goto LABEL_45;
      }
      else
      {
        v21 = *(_QWORD *)(qword_180011940 + 232);
        if ( !v21 )
          goto LABEL_45;
      }
      ++*(_DWORD *)v21;
      v23 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v21);
      v10 = (*(_DWORD *)v21)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
      if ( v23 != -1 )
      {
        if ( v23 )
        {
          v15 = (_DWORD *)v4[5];
          if ( v15 )
            ++*v15;
          v29 = v15 == 0;
          goto LABEL_95;
        }
        v24 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v25 = v4[6];
        if ( v25 )
        {
          ++*(_DWORD *)v25;
          v26 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v53, v25, 1);
          v10 = (*(_DWORD *)v25)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v25 + 8) + 48LL))(v25);
        }
        else
        {
          v26 = 0;
        }
        v30 = qword_180011940;
        v31 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
        v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v33 = v58;
        if ( v58 )
        {
          ++*v58;
          v30 = qword_180011940;
        }
        v34 = *(__int64 (__fastcall **)(_DWORD *, __int64))(v30 + 144);
        v35 = (_DWORD *)v4[7];
        if ( v35 )
          ++*v35;
        v36 = v34(v35, 30);
        v37 = v36;
        if ( v33 && v36 )
        {
          v38 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v33, v36);
          v10 = (*v33)-- == 1;
          if ( v10 )
LABEL_63:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v33 + 1) + 48LL))(v33);
        }
        else
        {
          v38 = 0;
          if ( v33 )
          {
            v10 = (*v33)-- == 1;
            if ( v10 )
              goto LABEL_63;
          }
        }
        if ( v37 )
        {
          v10 = (*(_DWORD *)v37)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
        }
        v39 = v4[3];
        if ( v39 )
        {
          ++*(_DWORD *)v39;
          if ( !v38 )
          {
            v40 = 0;
LABEL_77:
            v10 = (*(_DWORD *)v39)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
LABEL_79:
            v41 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            v42 = (_DWORD *)v4[8];
            if ( v42 )
              ++*v42;
            v43 = (_DWORD *)v4[5];
            if ( v43 )
              ++*v43;
            v44 = v41(1, 2);
            v45 = 0;
            v46 = v32(0, v40, 1, 0, v44, 0);
            if ( !v46 )
              goto LABEL_94;
            v47 = v46;
            v48 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v46);
            if ( v48 >= 0 )
            {
              if ( v48 )
              {
                v45 = (_DWORD *)v47;
LABEL_94:
                v50 = v31(1, 1, v45);
                v15 = (_DWORD *)v24(0, v26, 1, 0, v50, 0);
                v29 = v15 == 0;
LABEL_95:
                v13 = 2 - v29;
                goto LABEL_96;
              }
              v10 = (*(_DWORD *)v47)-- == 1;
              if ( v10 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
              v49 = (_DWORD *)v4[5];
              if ( v49 )
              {
                ++*v49;
                v45 = 0;
                if ( (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v49) >= 0 )
                  v45 = v49;
                goto LABEL_94;
              }
            }
            v45 = 0;
            goto LABEL_94;
          }
          v40 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v38, v39);
          v10 = (*(_DWORD *)v38)-- == 1;
          if ( v10 )
          {
LABEL_70:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v38 + 8) + 48LL))(v38);
            if ( !v39 )
              goto LABEL_79;
            goto LABEL_77;
          }
        }
        else
        {
          v40 = 0;
          if ( !v38 )
            goto LABEL_79;
          v10 = (*(_DWORD *)v38)-- == 1;
          if ( v10 )
            goto LABEL_70;
        }
        if ( !v39 )
          goto LABEL_79;
        goto LABEL_77;
      }
    }
  }
LABEL_45:
  v15 = 0;
  v27 = v56;
  if ( !v56 )
    goto LABEL_97;
LABEL_46:
  v10 = (*(_DWORD *)v27)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*(_QWORD *)(v27 + 8) + 48LL))();
    v28 = v57;
    if ( !v57 )
      goto LABEL_99;
    goto LABEL_98;
  }
LABEL_97:
  v28 = v57;
  if ( !v57 )
    goto LABEL_99;
LABEL_98:
  v10 = (*v28)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v28 + 1) + 48LL))();
    v51 = v58;
    if ( !v58 )
      goto LABEL_101;
    goto LABEL_100;
  }
LABEL_99:
  v51 = v58;
  if ( !v58 )
    goto LABEL_101;
LABEL_100:
  v10 = (*v51)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v51 + 1) + 48LL))();
    if ( v13 == 1 )
      goto LABEL_102;
    goto LABEL_108;
  }
LABEL_101:
  if ( v13 == 1 )
  {
LABEL_102:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_108:
  if ( v15 )
    return v15;
  v15 = *(_DWORD **)(qword_180011940 + 224);
  if ( v15 )
  {
    ++*v15;
    return v15;
  }
  return 0;
}


// 0x18000e470 CardMasterMergeLogic_get_cell_card_top_next_color

void *__fastcall CardMasterMergeLogic_get_cell_card_top_next_color(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, __int64 *); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  _DWORD *v12; // r8
  int v13; // ebx
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  __int64 v17; // rdi
  int v18; // eax
  _DWORD *v19; // rcx
  __int64 (__fastcall *v20)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v21)(_BYTE *, __int64, __int64); // r14
  __int64 v22; // rdi
  __int64 v23; // rsi
  __int64 v24; // rax
  __int64 (__fastcall *v25)(__int64, __int64); // rax
  __int64 v26; // rax
  __int64 v27; // rax
  _DWORD *v28; // r9
  __int64 v29; // rax
  __int64 v30; // rsi
  int v31; // edi
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v33; // rsi
  __int64 v34; // r14
  __int64 v35; // rcx
  _DWORD *v36; // rcx
  bool v37; // cf
  __int64 v38; // rax
  __int64 (__fastcall *v39)(__int64, __int64, _DWORD *); // r13
  __int64 (__fastcall *v40)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v41; // rdi
  __int64 (__fastcall *v42)(_DWORD *, __int64); // rax
  _DWORD *v43; // rcx
  __int64 v44; // rax
  __int64 v45; // rsi
  __int64 v46; // rbx
  __int64 v47; // rsi
  __int64 v48; // rdi
  __int64 (__fastcall *v49)(__int64, __int64); // rax
  _DWORD *v50; // r8
  _DWORD *v51; // r9
  __int64 v52; // rax
  _DWORD *v53; // rsi
  __int64 v54; // rax
  __int64 v55; // rdi
  int v56; // eax
  _DWORD *v57; // rdi
  __int64 v58; // rax
  _DWORD *v59; // rcx
  _BYTE v61[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v62; // [rsp+38h] [rbp-70h]
  _QWORD *v63; // [rsp+48h] [rbp-60h]
  __int64 v64; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v65; // [rsp+58h] [rbp-50h]
  _DWORD *v66; // [rsp+60h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v61, 0, 56);
  v62 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v63 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v61, args, 2, &v64) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v65;
  if ( v65 )
    ++*v65;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
LABEL_27:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
    goto LABEL_27;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v10 = (*v7)-- == 1;
  if ( !v10 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v12 = (_DWORD *)v4[4];
  if ( v12 )
    ++*v12;
  v13 = 1;
  v14 = v11(1, 1);
  v15 = 0;
  v16 = v6(0, v9, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_97;
  v17 = v16;
  v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
  if ( v18 < 0 )
    goto LABEL_46;
  if ( !v18 )
  {
    v10 = (*(_DWORD *)v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
    v15 = 0;
    v24 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( v24 )
    {
      v17 = v24;
      if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v24) < 0 )
        goto LABEL_46;
      goto LABEL_20;
    }
LABEL_97:
    v35 = v64;
    if ( !v64 )
      goto LABEL_98;
    goto LABEL_47;
  }
LABEL_20:
  v19 = v66;
  v66 = (_DWORD *)v17;
  if ( v19 )
  {
    v10 = (*v19)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  }
  v20 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v21 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 64);
  v22 = v4[5];
  if ( v22 )
  {
    ++*(_DWORD *)v22;
    v23 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v61, v22, 1);
    v10 = (*(_DWORD *)v22)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
  }
  else
  {
    v23 = 0;
  }
  v25 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v66 )
    ++*v66;
  v13 = 1;
  v26 = v25(1, 1);
  v27 = v20(0, v23, 1, 0, v26, 0);
  v28 = (_DWORD *)v4[6];
  if ( v28 )
    ++*v28;
  v29 = v21(v61, 1, v27);
  if ( v29 )
  {
    v30 = v29;
    v31 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v29);
    v10 = (*(_DWORD *)v30)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
    if ( v31 != -1 )
    {
      if ( v31 )
      {
        v15 = (_DWORD *)v4[7];
        if ( v15 )
          ++*v15;
        v37 = v15 == 0;
        goto LABEL_96;
      }
      v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v33 = v4[8];
      if ( v33 )
      {
        ++*(_DWORD *)v33;
        v34 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v61, v33, 1);
        v10 = (*(_DWORD *)v33)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v33 + 8) + 48LL))(v33);
      }
      else
      {
        v34 = 0;
      }
      v38 = qword_180011940;
      v39 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
      v40 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v41 = v66;
      if ( v66 )
      {
        ++*v66;
        v38 = qword_180011940;
      }
      v42 = *(__int64 (__fastcall **)(_DWORD *, __int64))(v38 + 144);
      v43 = (_DWORD *)v4[9];
      if ( v43 )
        ++*v43;
      v44 = v42(v43, 30);
      v45 = v44;
      if ( v41 && v44 )
      {
        v46 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v41, v44);
        v10 = (*v41)-- == 1;
        if ( v10 )
LABEL_64:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v41 + 1) + 48LL))(v41);
      }
      else
      {
        v46 = 0;
        if ( v41 )
        {
          v10 = (*v41)-- == 1;
          if ( v10 )
            goto LABEL_64;
        }
      }
      if ( v45 )
      {
        v10 = (*(_DWORD *)v45)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
      }
      v47 = v4[3];
      if ( v47 )
      {
        ++*(_DWORD *)v47;
        if ( !v46 )
        {
          v48 = 0;
LABEL_78:
          v10 = (*(_DWORD *)v47)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
LABEL_80:
          v49 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
          v50 = (_DWORD *)v4[10];
          if ( v50 )
            ++*v50;
          v51 = (_DWORD *)v4[7];
          if ( v51 )
            ++*v51;
          v52 = v49(1, 2);
          v53 = 0;
          v54 = v40(0, v48, 1, 0, v52, 0);
          if ( !v54 )
            goto LABEL_95;
          v55 = v54;
          v56 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v54);
          if ( v56 >= 0 )
          {
            if ( v56 )
            {
              v53 = (_DWORD *)v55;
LABEL_95:
              v58 = v39(1, 1, v53);
              v15 = (_DWORD *)v32(0, v34, 1, 0, v58, 0);
              v37 = v15 == 0;
LABEL_96:
              v13 = 2 - v37;
              goto LABEL_97;
            }
            v10 = (*(_DWORD *)v55)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
            v57 = (_DWORD *)v4[7];
            if ( v57 )
            {
              ++*v57;
              v53 = 0;
              if ( (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v57) >= 0 )
                v53 = v57;
              goto LABEL_95;
            }
          }
          v53 = 0;
          goto LABEL_95;
        }
        v48 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v46, v47);
        v10 = (*(_DWORD *)v46)-- == 1;
        if ( v10 )
        {
LABEL_71:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
          if ( !v47 )
            goto LABEL_80;
          goto LABEL_78;
        }
      }
      else
      {
        v48 = 0;
        if ( !v46 )
          goto LABEL_80;
        v10 = (*(_DWORD *)v46)-- == 1;
        if ( v10 )
          goto LABEL_71;
      }
      if ( !v47 )
        goto LABEL_80;
      goto LABEL_78;
    }
  }
LABEL_46:
  v15 = 0;
  v35 = v64;
  if ( !v64 )
    goto LABEL_98;
LABEL_47:
  v10 = (*(_DWORD *)v35)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*(_QWORD *)(v35 + 8) + 48LL))();
    v36 = v65;
    if ( !v65 )
      goto LABEL_100;
    goto LABEL_99;
  }
LABEL_98:
  v36 = v65;
  if ( !v65 )
    goto LABEL_100;
LABEL_99:
  v10 = (*v36)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v36 + 1) + 48LL))();
    v59 = v66;
    if ( !v66 )
      goto LABEL_102;
    goto LABEL_101;
  }
LABEL_100:
  v59 = v66;
  if ( !v66 )
    goto LABEL_102;
LABEL_101:
  v10 = (*v59)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
    if ( v13 == 1 )
      goto LABEL_103;
    goto LABEL_109;
  }
LABEL_102:
  if ( v13 == 1 )
  {
LABEL_103:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_109:
  if ( v15 )
    return v15;
  v15 = *(_DWORD **)(qword_180011940 + 224);
  if ( v15 )
  {
    ++*v15;
    return v15;
  }
  return 0;
}


// 0x18000ea40 CardMasterMergeLogic_get_cell_card_top_next_num

void *__fastcall CardMasterMergeLogic_get_cell_card_top_next_num(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, __int64 *); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  _DWORD *v12; // r8
  int v13; // ebx
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  _DWORD *v17; // rdi
  int v18; // eax
  _DWORD *v19; // rcx
  int v20; // esi
  __int64 v21; // rsi
  __int64 v22; // rax
  int v23; // edi
  __int64 (__fastcall *v24)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v25; // rsi
  __int64 v26; // r14
  __int64 v27; // rcx
  _DWORD *v28; // rcx
  bool v29; // cf
  __int64 v30; // rax
  __int64 (__fastcall *v31)(__int64, __int64, _DWORD *); // r13
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v33; // rdi
  __int64 (__fastcall *v34)(_DWORD *, __int64); // rax
  _DWORD *v35; // rcx
  __int64 v36; // rax
  __int64 v37; // rsi
  __int64 v38; // rbx
  __int64 v39; // rsi
  __int64 v40; // rdi
  __int64 (__fastcall *v41)(__int64, __int64); // rax
  _DWORD *v42; // r8
  _DWORD *v43; // r9
  __int64 v44; // rax
  _DWORD *v45; // rsi
  __int64 v46; // rax
  __int64 v47; // rdi
  int v48; // eax
  _DWORD *v49; // rdi
  __int64 v50; // rax
  _DWORD *v51; // rcx
  _BYTE v53[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v54; // [rsp+38h] [rbp-70h]
  _QWORD *v55; // [rsp+48h] [rbp-60h]
  __int64 v56; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v57; // [rsp+58h] [rbp-50h]
  _DWORD *v58; // [rsp+60h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v53, 0, 56);
  v54 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v55 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v53, args, 2, &v56) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v57;
  if ( v57 )
    ++*v57;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
LABEL_31:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    goto LABEL_15;
  }
  ++*(_DWORD *)v8;
  if ( !v7 )
  {
    v9 = 0;
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
      goto LABEL_15;
    goto LABEL_31;
  }
  v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
  v10 = (*v7)-- == 1;
  if ( !v10 )
    goto LABEL_13;
LABEL_9:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v12 = (_DWORD *)v4[4];
  if ( v12 )
    ++*v12;
  v13 = 1;
  v14 = v11(1, 1);
  v15 = 0;
  v16 = v6(0, v9, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_96;
  v17 = (_DWORD *)v16;
  v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
  if ( v18 < 0 )
    goto LABEL_45;
  if ( !v18 )
  {
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
    v15 = 0;
    v22 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( v22 )
    {
      v17 = (_DWORD *)v22;
      if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v22) < 0 )
        goto LABEL_45;
      goto LABEL_20;
    }
LABEL_96:
    v27 = v56;
    if ( !v56 )
      goto LABEL_97;
    goto LABEL_46;
  }
LABEL_20:
  v19 = v58;
  v58 = v17;
  if ( !v19 )
    goto LABEL_26;
  v10 = (*v19)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  v17 = v58;
  if ( v58 )
  {
LABEL_26:
    ++*v17;
    v20 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v17);
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
    if ( v20 >= 0 )
    {
      if ( v20 )
      {
        v21 = *(_QWORD *)(qword_180011940 + 240);
        if ( !v21 )
          goto LABEL_45;
      }
      else
      {
        v21 = *(_QWORD *)(qword_180011940 + 232);
        if ( !v21 )
          goto LABEL_45;
      }
      ++*(_DWORD *)v21;
      v23 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v21);
      v10 = (*(_DWORD *)v21)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
      if ( v23 != -1 )
      {
        if ( v23 )
        {
          v15 = (_DWORD *)v4[5];
          if ( v15 )
            ++*v15;
          v29 = v15 == 0;
          goto LABEL_95;
        }
        v24 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v25 = v4[6];
        if ( v25 )
        {
          ++*(_DWORD *)v25;
          v26 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180011940 + 96))(v53, v25, 1);
          v10 = (*(_DWORD *)v25)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v25 + 8) + 48LL))(v25);
        }
        else
        {
          v26 = 0;
        }
        v30 = qword_180011940;
        v31 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
        v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
        v33 = v58;
        if ( v58 )
        {
          ++*v58;
          v30 = qword_180011940;
        }
        v34 = *(__int64 (__fastcall **)(_DWORD *, __int64))(v30 + 144);
        v35 = (_DWORD *)v4[7];
        if ( v35 )
          ++*v35;
        v36 = v34(v35, 30);
        v37 = v36;
        if ( v33 && v36 )
        {
          v38 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 392))(v33, v36);
          v10 = (*v33)-- == 1;
          if ( v10 )
LABEL_63:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v33 + 1) + 48LL))(v33);
        }
        else
        {
          v38 = 0;
          if ( v33 )
          {
            v10 = (*v33)-- == 1;
            if ( v10 )
              goto LABEL_63;
          }
        }
        if ( v37 )
        {
          v10 = (*(_DWORD *)v37)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
        }
        v39 = v4[3];
        if ( v39 )
        {
          ++*(_DWORD *)v39;
          if ( !v38 )
          {
            v40 = 0;
LABEL_77:
            v10 = (*(_DWORD *)v39)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
LABEL_79:
            v41 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            v42 = (_DWORD *)v4[8];
            if ( v42 )
              ++*v42;
            v43 = (_DWORD *)v4[5];
            if ( v43 )
              ++*v43;
            v44 = v41(1, 2);
            v45 = 0;
            v46 = v32(0, v40, 1, 0, v44, 0);
            if ( !v46 )
              goto LABEL_94;
            v47 = v46;
            v48 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v46);
            if ( v48 >= 0 )
            {
              if ( v48 )
              {
                v45 = (_DWORD *)v47;
LABEL_94:
                v50 = v31(1, 1, v45);
                v15 = (_DWORD *)v24(0, v26, 1, 0, v50, 0);
                v29 = v15 == 0;
LABEL_95:
                v13 = 2 - v29;
                goto LABEL_96;
              }
              v10 = (*(_DWORD *)v47)-- == 1;
              if ( v10 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
              v49 = (_DWORD *)v4[5];
              if ( v49 )
              {
                ++*v49;
                v45 = 0;
                if ( (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v49) >= 0 )
                  v45 = v49;
                goto LABEL_94;
              }
            }
            v45 = 0;
            goto LABEL_94;
          }
          v40 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 384))(v38, v39);
          v10 = (*(_DWORD *)v38)-- == 1;
          if ( v10 )
          {
LABEL_70:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v38 + 8) + 48LL))(v38);
            if ( !v39 )
              goto LABEL_79;
            goto LABEL_77;
          }
        }
        else
        {
          v40 = 0;
          if ( !v38 )
            goto LABEL_79;
          v10 = (*(_DWORD *)v38)-- == 1;
          if ( v10 )
            goto LABEL_70;
        }
        if ( !v39 )
          goto LABEL_79;
        goto LABEL_77;
      }
    }
  }
LABEL_45:
  v15 = 0;
  v27 = v56;
  if ( !v56 )
    goto LABEL_97;
LABEL_46:
  v10 = (*(_DWORD *)v27)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*(_QWORD *)(v27 + 8) + 48LL))();
    v28 = v57;
    if ( !v57 )
      goto LABEL_99;
    goto LABEL_98;
  }
LABEL_97:
  v28 = v57;
  if ( !v57 )
    goto LABEL_99;
LABEL_98:
  v10 = (*v28)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v28 + 1) + 48LL))();
    v51 = v58;
    if ( !v58 )
      goto LABEL_101;
    goto LABEL_100;
  }
LABEL_99:
  v51 = v58;
  if ( !v58 )
    goto LABEL_101;
LABEL_100:
  v10 = (*v51)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v51 + 1) + 48LL))();
    if ( v13 == 1 )
      goto LABEL_102;
    goto LABEL_108;
  }
LABEL_101:
  if ( v13 == 1 )
  {
LABEL_102:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_108:
  if ( v15 )
    return v15;
  v15 = *(_DWORD **)(qword_180011940 + 224);
  if ( v15 )
  {
    ++*v15;
    return v15;
  }
  return 0;
}


// 0x18000efb0 CardMasterMergeLogic_is_cell_card_pure_color

void *__fastcall CardMasterMergeLogic_is_cell_card_pure_color(void *frame, void *args)
{
  _QWORD *v4; // r13
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v7; // rbx
  __int64 v8; // rsi
  __int64 v9; // rdi
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64); // rax
  _DWORD *v12; // r8
  int v13; // ebx
  __int64 v14; // rax
  _DWORD *v15; // rsi
  __int64 v16; // rax
  __int64 v17; // rdi
  int v18; // eax
  _DWORD *v19; // rcx
  _DWORD *v20; // rax
  _DWORD *v21; // rcx
  _DWORD *v22; // rax
  _DWORD *v23; // rcx
  _DWORD *v24; // rsi
  __int64 v25; // rax
  __int64 v26; // r14
  __int64 v27; // rax
  _DWORD *v28; // rcx
  __int64 v29; // rax
  __int64 v30; // rcx
  _DWORD *v31; // rcx
  __int64 v32; // rax
  __int64 (__fastcall *v33)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v34; // rsi
  __int64 v35; // r12
  __int64 (__fastcall *v36)(__int64, __int64, _DWORD *); // r15
  __int64 (__fastcall *v37)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v38; // rbx
  __int64 v39; // rsi
  __int64 v40; // rdi
  __int64 (__fastcall *v41)(__int64, __int64); // rax
  _DWORD *v42; // r8
  _DWORD *v43; // r9
  __int64 v44; // rax
  __int64 v45; // rax
  _DWORD *v46; // rsi
  __int64 v47; // rdi
  int v48; // eax
  _BOOL8 v49; // rbp
  __int64 v50; // rax
  __int64 v51; // rax
  _DWORD *v52; // rcx
  __int64 (__fastcall *v53)(char *, __int64); // rax
  _DWORD *v54; // r9
  __int64 v55; // rax
  __int64 v56; // rsi
  int v57; // edi
  _DWORD *v58; // rax
  _DWORD *v59; // rcx
  _DWORD *v60; // rax
  _DWORD *v61; // rcx
  __int64 (__fastcall *v62)(char *, __int64); // rax
  __int64 v63; // rax
  __int64 v64; // rsi
  int v65; // edi
  __int64 (__fastcall *v66)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v67; // rcx
  _DWORD *v68; // rdx
  int v69; // ebp
  _DWORD *v70; // rcx
  _DWORD *v71; // rcx
  _DWORD *v72; // rcx
  _DWORD *v73; // rcx
  _DWORD *v74; // rcx
  __int64 (__fastcall *v76)(char *, __int64); // rax
  _DWORD *v77; // r9
  char v78[8]; // [rsp+30h] [rbp-A8h] BYREF
  __int64 v79; // [rsp+38h] [rbp-A0h]
  _QWORD *v80; // [rsp+48h] [rbp-90h]
  __int64 v81; // [rsp+50h] [rbp-88h] BYREF
  _DWORD *v82; // [rsp+58h] [rbp-80h]
  _DWORD *v83; // [rsp+60h] [rbp-78h]
  _DWORD *v84; // [rsp+68h] [rbp-70h]
  _DWORD *v85; // [rsp+70h] [rbp-68h]
  _DWORD *v86; // [rsp+78h] [rbp-60h]
  _DWORD *v87; // [rsp+80h] [rbp-58h]
  __int64 v88; // [rsp+90h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v78, 0, 88);
  v79 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v80 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v78, args, 2, &v81) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v7 = v82;
  if ( v82 )
    ++*v82;
  v8 = v4[3];
  if ( v8 )
  {
    ++*(_DWORD *)v8;
    if ( !v7 )
    {
      v9 = 0;
      v10 = (*(_DWORD *)v8)-- == 1;
      if ( !v10 )
        goto LABEL_15;
      goto LABEL_39;
    }
    v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v7, v8);
    v10 = (*v7)-- == 1;
    if ( v10 )
      goto LABEL_9;
  }
  else
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v10 = (*v7)-- == 1;
    if ( v10 )
    {
LABEL_9:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
      if ( !v8 )
        goto LABEL_15;
LABEL_14:
      v10 = (*(_DWORD *)v8)-- == 1;
      if ( !v10 )
        goto LABEL_15;
LABEL_39:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
      goto LABEL_15;
    }
  }
  if ( v8 )
    goto LABEL_14;
LABEL_15:
  v11 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v12 = (_DWORD *)v4[4];
  if ( v12 )
    ++*v12;
  v13 = 1;
  v14 = v11(1, 1);
  v15 = 0;
  v16 = v6(0, v9, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_46;
  v17 = v16;
  v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
  if ( v18 < 0 )
    goto LABEL_125;
  if ( v18 )
    goto LABEL_20;
  v10 = (*(_DWORD *)v17)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
  v15 = 0;
  v29 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
  if ( !v29 )
  {
LABEL_46:
    v30 = v81;
    if ( !v81 )
      goto LABEL_126;
    goto LABEL_47;
  }
  v17 = v29;
  if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v29) < 0 )
    goto LABEL_125;
LABEL_20:
  v19 = v83;
  v83 = (_DWORD *)v17;
  if ( v19 )
  {
    v10 = (*v19)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  }
  v20 = (_DWORD *)v4[5];
  if ( !v20 )
  {
    v15 = 0;
    goto LABEL_46;
  }
  ++*v20;
  v21 = v84;
  v84 = v20;
  if ( v21 )
  {
    v10 = (*v21)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v21 + 1) + 48LL))();
  }
  v22 = (_DWORD *)v4[5];
  if ( !v22 )
    goto LABEL_125;
  ++*v22;
  v23 = v85;
  v85 = v22;
  if ( v23 )
  {
    v10 = (*v23)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v23 + 1) + 48LL))();
  }
  v24 = v83;
  if ( !v83 )
    goto LABEL_125;
  ++*v83;
  v25 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v24);
  if ( !v25 )
    goto LABEL_125;
  v26 = v25;
  v10 = (*v24)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v24 + 1) + 48LL))(v24);
  v27 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v26);
  if ( !v27 )
  {
LABEL_118:
    v49 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
    v10 = (*(_DWORD *)v26)-- == 1;
    if ( !v10 )
      goto LABEL_123;
LABEL_119:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
    v13 = 1;
    if ( !v49 )
    {
      v69 = 1;
      goto LABEL_152;
    }
LABEL_125:
    v15 = 0;
    v30 = v81;
    if ( !v81 )
      goto LABEL_126;
    goto LABEL_47;
  }
  v88 = v26;
  v28 = v86;
  v86 = (_DWORD *)v27;
  if ( v28 )
    goto LABEL_53;
  while ( 1 )
  {
    v33 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v34 = v4[6];
    if ( v34 )
    {
      ++*(_DWORD *)v34;
      v35 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v78, v34, 1);
      v10 = (*(_DWORD *)v34)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v34 + 8) + 48LL))(v34);
    }
    else
    {
      v35 = 0;
    }
    v36 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
    v37 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v38 = v86;
    if ( v86 )
      ++*v86;
    v39 = v4[3];
    if ( v39 )
    {
      ++*(_DWORD *)v39;
      if ( !v38 )
      {
        v40 = 0;
LABEL_71:
        v10 = (*(_DWORD *)v39)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
        goto LABEL_73;
      }
      v40 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v38, v39);
      v10 = (*v38)-- == 1;
      if ( v10 )
        goto LABEL_64;
    }
    else
    {
      v40 = 0;
      if ( !v38 )
        goto LABEL_73;
      v10 = (*v38)-- == 1;
      if ( v10 )
      {
LABEL_64:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v38 + 1) + 48LL))(v38);
        if ( v39 )
          goto LABEL_71;
        goto LABEL_73;
      }
    }
    if ( v39 )
      goto LABEL_71;
LABEL_73:
    v41 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    v42 = (_DWORD *)v4[7];
    if ( v42 )
      ++*v42;
    v43 = (_DWORD *)v4[5];
    if ( v43 )
      ++*v43;
    v44 = v41(1, 2);
    v45 = v37(0, v40, 1, 0, v44, 0);
    v46 = 0;
    if ( v45 )
    {
      v47 = v45;
      v48 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v45);
      if ( v48 < 0 )
        goto LABEL_85;
      if ( v48 )
      {
        v46 = (_DWORD *)v47;
        goto LABEL_86;
      }
      v10 = (*(_DWORD *)v47)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
      v46 = (_DWORD *)v4[5];
      if ( !v46 || (++*v46, (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v46) < 0) )
LABEL_85:
        v46 = 0;
    }
LABEL_86:
    LODWORD(v49) = 1;
    v50 = v36(1, 1, v46);
    v51 = v33(0, v35, 1, 0, v50, 0);
    if ( !v51 )
      break;
    v52 = v87;
    v87 = (_DWORD *)v51;
    v26 = v88;
    if ( v52 )
    {
      v10 = (*v52)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v52 + 1) + 48LL))();
    }
    v53 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
    if ( v84 )
      ++*v84;
    v54 = (_DWORD *)v4[5];
    if ( v54 )
      ++*v54;
    v55 = v53(v78, 2);
    if ( !v55 )
      goto LABEL_122;
    v56 = v55;
    v57 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v55);
    v10 = (*(_DWORD *)v56)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v56 + 8) + 48LL))(v56);
    if ( v57 )
    {
      if ( v57 == -1 )
        goto LABEL_122;
      v58 = v87;
      if ( !v87 )
        goto LABEL_122;
      ++*v87;
      v59 = v84;
      v84 = v58;
      if ( v59 )
      {
        v10 = (*v59)-- == 1;
        if ( v10 )
          (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
      }
      v60 = (_DWORD *)v4[8];
      if ( !v60 )
        goto LABEL_122;
      ++*v60;
      v61 = v85;
      v85 = v60;
      if ( v61 )
      {
        v10 = (*v61)-- == 1;
        if ( v10 )
          (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
      }
    }
    else
    {
      v62 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
      if ( v87 )
        ++*v87;
      if ( v84 )
        ++*v84;
      v63 = v62(v78, 3);
      if ( !v63 )
        goto LABEL_122;
      v64 = v63;
      v65 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v63);
      v10 = (*(_DWORD *)v64)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v64 + 8) + 48LL))(v64);
      if ( v65 )
      {
        if ( v65 == -1 )
          goto LABEL_122;
        v66 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180011940 + 32);
        v67 = v85;
        v68 = (_DWORD *)v4[8];
        if ( v68 )
          ++*v68;
        v85 = (_DWORD *)v66(v67, v68, 14);
        if ( !v85 )
          goto LABEL_122;
      }
    }
    v32 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v26);
    if ( !v32 )
      goto LABEL_118;
    v28 = v86;
    v86 = (_DWORD *)v32;
    if ( v28 )
    {
LABEL_53:
      v10 = (*v28)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v28 + 1) + 48LL))();
    }
  }
  v26 = v88;
LABEL_122:
  v10 = (*(_DWORD *)v26)-- == 1;
  if ( v10 )
    goto LABEL_119;
LABEL_123:
  v13 = 1;
  if ( v49 )
    goto LABEL_125;
  v69 = 1;
LABEL_152:
  v76 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
  if ( v85 )
    ++*v85;
  v77 = (_DWORD *)v4[8];
  if ( v77 )
    ++*v77;
  v15 = (_DWORD *)v76(v78, 2);
  if ( v15 )
    v69 = 2;
  v13 = v69;
  v30 = v81;
  if ( !v81 )
  {
LABEL_126:
    v31 = v82;
    if ( v82 )
      goto LABEL_127;
    goto LABEL_129;
  }
LABEL_47:
  v10 = (*(_DWORD *)v30)-- == 1;
  if ( !v10 )
    goto LABEL_126;
  (*(void (**)(void))(*(_QWORD *)(v30 + 8) + 48LL))();
  v31 = v82;
  if ( v82 )
  {
LABEL_127:
    v10 = (*v31)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v31 + 1) + 48LL))();
  }
LABEL_129:
  v70 = v83;
  if ( v83 )
  {
    v10 = (*v83)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v70 + 1) + 48LL))();
  }
  v71 = v84;
  if ( v84 )
  {
    v10 = (*v84)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
  }
  v72 = v85;
  if ( v85 )
  {
    v10 = (*v85)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v72 + 1) + 48LL))();
  }
  v73 = v86;
  if ( v86 )
  {
    v10 = (*v86)-- == 1;
    if ( v10 )
    {
      (*(void (**)(void))(*((_QWORD *)v73 + 1) + 48LL))();
      v74 = v87;
      if ( !v87 )
        goto LABEL_142;
LABEL_141:
      v10 = (*v74)-- == 1;
      if ( !v10 )
        goto LABEL_142;
      (*(void (**)(void))(*((_QWORD *)v74 + 1) + 48LL))();
      if ( v13 != 1 )
        goto LABEL_149;
LABEL_143:
      (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
      return 0;
    }
  }
  v74 = v87;
  if ( v87 )
    goto LABEL_141;
LABEL_142:
  if ( v13 == 1 )
    goto LABEL_143;
LABEL_149:
  if ( !v15 )
  {
    v15 = *(_DWORD **)(qword_180011940 + 224);
    if ( v15 )
    {
      ++*v15;
      return v15;
    }
    return 0;
  }
  return v15;
}


// 0x18000f7c0 CardMasterMergeLogic__can_cell_participate

void *__fastcall CardMasterMergeLogic__can_cell_participate(void *frame, void *args)
{
  _QWORD *v4; // rbx
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  _DWORD *v6; // rsi
  int v7; // ebp
  int v8; // edi
  bool v9; // zf
  __int64 v10; // rsi
  int v11; // edi
  __int64 (__fastcall *v12)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 (__fastcall *v13)(char *, __int64, __int64); // r13
  __int64 v14; // rsi
  __int64 v15; // rax
  _QWORD *v16; // rsi
  __int64 v17; // rcx
  _DWORD *v18; // rcx
  __int64 (__fastcall *v20)(__int64, __int64, __int64); // rbp
  __int64 (__fastcall *v21)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v22; // rsi
  __int64 v23; // rdi
  __int64 v24; // r15
  __int64 (__fastcall *v25)(__int64, __int64); // rax
  _DWORD *v26; // r8
  _DWORD *v27; // r9
  __int64 v28; // rax
  __int64 v29; // rax
  __int64 v30; // rax
  __int64 v31; // rax
  _DWORD *v32; // r9
  __int64 v33; // rax
  int v34; // eax
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 (__fastcall *v36)(char *, __int64, __int64); // r14
  __int64 v37; // rsi
  __int64 (__fastcall *v38)(__int64, __int64, __int64); // r13
  __int64 (__fastcall *v39)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rax
  _DWORD *v40; // rsi
  __int64 v41; // rdi
  __int64 v42; // r15
  __int64 (__fastcall *v43)(__int64, __int64); // rax
  _DWORD *v44; // r8
  _DWORD *v45; // r9
  __int64 v46; // rax
  __int64 v47; // rax
  __int64 v48; // rax
  __int64 v49; // rax
  _DWORD *v50; // r9
  __int64 v51; // rax
  int v52; // eax
  __int64 (__fastcall *v53)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v54; // rsi
  __int64 v55; // rax
  __int64 (__fastcall *v56)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v57)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v58; // rsi
  __int64 v59; // rdi
  __int64 v60; // r15
  __int64 (__fastcall *v61)(__int64, __int64); // rax
  _DWORD *v62; // r8
  _DWORD *v63; // r9
  __int64 v64; // rax
  __int64 v65; // rax
  __int64 v66; // rax
  __int64 v67; // rax
  _DWORD *v68; // r9
  __int64 v69; // rax
  int v70; // eax
  __int64 (__fastcall *v71)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 (__fastcall *v72)(char *, __int64, __int64); // r14
  __int64 v73; // rsi
  __int64 (__fastcall *v74)(__int64, __int64, __int64); // r13
  __int64 (__fastcall *v75)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rax
  _DWORD *v76; // rsi
  __int64 v77; // rdi
  __int64 v78; // r15
  __int64 (__fastcall *v79)(__int64, __int64); // rax
  _DWORD *v80; // r8
  _DWORD *v81; // r9
  __int64 v82; // rax
  __int64 v83; // rax
  __int64 v84; // rax
  __int64 v85; // rax
  _DWORD *v86; // r9
  __int64 v87; // rax
  int v88; // eax
  __int64 v89; // rsi
  __int64 v90; // r14
  __int64 (__fastcall *v91)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v92)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD, __int64, __int64); // r13
  _DWORD *v93; // rsi
  __int64 v94; // rdi
  __int64 v95; // r15
  __int64 (__fastcall *v96)(__int64, __int64); // rax
  _DWORD *v97; // r8
  __int64 v98; // rax
  __int64 v99; // rdi
  __int64 v100; // rax
  __int64 v101; // rsi
  int v102; // eax
  __int64 v103; // rax
  __int64 v104; // rsi
  __int64 v105; // rax
  __int64 v106; // rax
  _DWORD *v107; // r9
  __int64 v108; // rax
  _QWORD *v109; // rdi
  __int64 v110; // [rsp+30h] [rbp-88h]
  __int64 v111; // [rsp+30h] [rbp-88h]
  __int64 v112; // [rsp+30h] [rbp-88h]
  __int64 v113; // [rsp+30h] [rbp-88h]
  __int64 (__fastcall *v114)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+30h] [rbp-88h]
  __int64 v115; // [rsp+38h] [rbp-80h]
  __int64 (__fastcall *v116)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-80h]
  __int64 (__fastcall *v117)(char *, __int64, __int64); // [rsp+38h] [rbp-80h]
  __int64 (__fastcall *v118)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-80h]
  __int64 v119; // [rsp+38h] [rbp-80h]
  __int64 (__fastcall *v120)(char *, __int64, __int64); // [rsp+38h] [rbp-80h]
  char v121[8]; // [rsp+40h] [rbp-78h] BYREF
  __int64 v122; // [rsp+48h] [rbp-70h]
  _QWORD *v123; // [rsp+58h] [rbp-60h]
  __int64 v124; // [rsp+60h] [rbp-58h] BYREF
  _DWORD *v125; // [rsp+68h] [rbp-50h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v121, 0, 48);
  v122 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v123 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v121, args, 2, &v124) )
    return 0;
  v6 = v125;
  v7 = 1;
  if ( v125 )
  {
    ++*v125;
    v8 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v6);
    v9 = (*v6)-- == 1;
    if ( v9 )
    {
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v6 + 1) + 48LL))(v6);
      v9 = v8 == 0;
      if ( v8 < 0 )
        goto LABEL_20;
    }
    else
    {
      v9 = v8 == 0;
      if ( v8 < 0 )
        goto LABEL_20;
    }
    if ( v9 )
    {
      v10 = *(_QWORD *)(qword_180011940 + 232);
      if ( !v10 )
        goto LABEL_20;
    }
    else
    {
      v10 = *(_QWORD *)(qword_180011940 + 240);
      if ( !v10 )
        goto LABEL_20;
    }
    ++*(_DWORD *)v10;
    v11 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v10);
    v9 = (*(_DWORD *)v10)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
    if ( v11 != -1 )
    {
      if ( v11 )
      {
        v16 = (_QWORD *)v4[3];
        if ( v16 )
          ++*(_DWORD *)v16;
        v7 = 2 - (v16 == 0);
        v17 = v124;
        if ( !v124 )
          goto LABEL_22;
        goto LABEL_21;
      }
      v12 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v13 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 64);
      v14 = v4[4];
      if ( v14 )
      {
        ++*(_DWORD *)v14;
        v15 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v121, v14, 1);
        v9 = (*(_DWORD *)v14)-- == 1;
        v115 = v15;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
      }
      else
      {
        v115 = 0;
      }
      v20 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
      v21 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
      v22 = v125;
      if ( v125 )
        ++*v125;
      v23 = v4[5];
      if ( v23 )
      {
        ++*(_DWORD *)v23;
        if ( !v22 )
        {
          v24 = 0;
LABEL_51:
          v9 = (*(_DWORD *)v23)-- == 1;
          if ( v9 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v23 + 8) + 48LL))(v23);
LABEL_53:
          v25 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
          v26 = (_DWORD *)v4[6];
          if ( v26 )
            ++*v26;
          v27 = (_DWORD *)v4[7];
          if ( v27 )
            ++*v27;
          v28 = v25(1, 2);
          v29 = v21(0, v24, 1, 0, v28, 0);
          v30 = v20(1, 1, v29);
          v31 = v12(0, v115, 1, 0, v30, 0);
          v32 = (_DWORD *)v4[8];
          if ( v32 )
            ++*v32;
          v33 = v13(v121, 2, v31);
          if ( !v33 )
            goto LABEL_187;
          v16 = (_QWORD *)v33;
          v34 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v33);
          if ( v34 < 0 )
            goto LABEL_187;
          if ( !v34 )
            goto LABEL_188;
          v9 = (*(_DWORD *)v16)-- == 1;
          if ( v9 )
            (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
          v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
          v36 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 64);
          v37 = v4[4];
          if ( v37 )
          {
            ++*(_DWORD *)v37;
            v110 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v121, v37, 1);
            v9 = (*(_DWORD *)v37)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
          }
          else
          {
            v110 = 0;
          }
          v38 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
          v39 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
          v40 = v125;
          if ( v125 )
            ++*v125;
          v41 = v4[5];
          v116 = v39;
          if ( v41 )
          {
            ++*(_DWORD *)v41;
            if ( !v40 )
            {
              v42 = 0;
LABEL_80:
              v9 = (*(_DWORD *)v41)-- == 1;
              if ( v9 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
LABEL_82:
              v43 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
              v44 = (_DWORD *)v4[9];
              if ( v44 )
                ++*v44;
              v45 = (_DWORD *)v4[7];
              if ( v45 )
                ++*v45;
              v46 = v43(1, 2);
              v47 = v116(0, v42, 1, 0, v46, 0);
              v48 = v38(1, 1, v47);
              v49 = v35(0, v110, 1, 0, v48, 0);
              v50 = (_DWORD *)v4[7];
              if ( v50 )
                ++*v50;
              v51 = v36(v121, 2, v49);
              if ( !v51 )
                goto LABEL_187;
              v16 = (_QWORD *)v51;
              v52 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v51);
              if ( v52 < 0 )
                goto LABEL_187;
              if ( !v52 )
                goto LABEL_188;
              v9 = (*(_DWORD *)v16)-- == 1;
              if ( v9 )
                (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
              v53 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
              v54 = v4[4];
              v117 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 64);
              if ( v54 )
              {
                ++*(_DWORD *)v54;
                v55 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v121, v54, 1);
                v9 = (*(_DWORD *)v54)-- == 1;
                v111 = v55;
                if ( v9 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v54 + 8) + 48LL))(v54);
              }
              else
              {
                v111 = 0;
              }
              v56 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
              v57 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
              v58 = v125;
              if ( v125 )
                ++*v125;
              v59 = v4[5];
              if ( v59 )
              {
                ++*(_DWORD *)v59;
                if ( !v58 )
                {
                  v60 = 0;
LABEL_109:
                  v9 = (*(_DWORD *)v59)-- == 1;
                  if ( v9 )
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v59 + 8) + 48LL))(v59);
LABEL_111:
                  v61 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                  v62 = (_DWORD *)v4[10];
                  if ( v62 )
                    ++*v62;
                  v63 = (_DWORD *)v4[7];
                  if ( v63 )
                    ++*v63;
                  v64 = v61(1, 2);
                  v65 = v57(0, v60, 1, 0, v64, 0);
                  v66 = v56(1, 1, v65);
                  v67 = v53(0, v111, 1, 0, v66, 0);
                  v68 = (_DWORD *)v4[7];
                  if ( v68 )
                    ++*v68;
                  v69 = v117(v121, 2, v67);
                  if ( !v69 )
                    goto LABEL_187;
                  v16 = (_QWORD *)v69;
                  v70 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v69);
                  if ( v70 < 0 )
                    goto LABEL_187;
                  if ( !v70 )
                    goto LABEL_188;
                  v9 = (*(_DWORD *)v16)-- == 1;
                  if ( v9 )
                    (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
                  v71 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                  v72 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 64);
                  v73 = v4[4];
                  if ( v73 )
                  {
                    ++*(_DWORD *)v73;
                    v112 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v121, v73, 1);
                    v9 = (*(_DWORD *)v73)-- == 1;
                    if ( v9 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v73 + 8) + 48LL))(v73);
                  }
                  else
                  {
                    v112 = 0;
                  }
                  v74 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                  v75 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                  v76 = v125;
                  if ( v125 )
                    ++*v125;
                  v77 = v4[5];
                  v118 = v75;
                  if ( v77 )
                  {
                    ++*(_DWORD *)v77;
                    if ( !v76 )
                    {
                      v78 = 0;
LABEL_138:
                      v9 = (*(_DWORD *)v77)-- == 1;
                      if ( v9 )
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v77 + 8) + 48LL))(v77);
LABEL_140:
                      v79 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                      v80 = (_DWORD *)v4[11];
                      if ( v80 )
                        ++*v80;
                      v81 = (_DWORD *)v4[7];
                      if ( v81 )
                        ++*v81;
                      v82 = v79(1, 2);
                      v83 = v118(0, v78, 1, 0, v82, 0);
                      v84 = v74(1, 1, v83);
                      v85 = v71(0, v112, 1, 0, v84, 0);
                      v86 = (_DWORD *)v4[7];
                      if ( v86 )
                        ++*v86;
                      v87 = v72(v121, 4, v85);
                      if ( !v87 )
                        goto LABEL_187;
                      v16 = (_QWORD *)v87;
                      v88 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v87);
                      if ( v88 < 0 )
                        goto LABEL_187;
                      if ( !v88 )
                        goto LABEL_188;
                      v9 = (*(_DWORD *)v16)-- == 1;
                      if ( v9 )
                        (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
                      v113 = *(_QWORD *)(qword_180011940 + 48);
                      v119 = *(_QWORD *)(qword_180011940 + 64);
                      v89 = v4[12];
                      if ( v89 )
                      {
                        ++*(_DWORD *)v89;
                        v90 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v121, v89, 1);
                        v9 = (*(_DWORD *)v89)-- == 1;
                        if ( v9 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v89 + 8) + 48LL))(v89);
                      }
                      else
                      {
                        v90 = 0;
                      }
                      v91 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180011940 + 40);
                      v92 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD, __int64, __int64))(qword_180011940 + 48);
                      v93 = v125;
                      if ( v125 )
                        ++*v125;
                      v94 = v4[5];
                      if ( v94 )
                      {
                        ++*(_DWORD *)v94;
                        if ( !v93 )
                        {
                          v95 = 0;
LABEL_167:
                          v9 = (*(_DWORD *)v94)-- == 1;
                          if ( v9 )
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v94 + 8) + 48LL))(v94);
LABEL_169:
                          v96 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                          v97 = (_DWORD *)v4[13];
                          if ( v97 )
                            ++*v97;
                          v98 = v96(1, 1);
                          v99 = 0;
                          v100 = v92(0, v95, 1, 0, v98, 0, v113, v119);
                          if ( v100 )
                          {
                            v101 = v100;
                            v102 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v100);
                            if ( v102 < 0 )
                            {
                              v99 = 0;
                            }
                            else if ( v102 )
                            {
                              v99 = v101;
                            }
                            else
                            {
                              v9 = (*(_DWORD *)v101)-- == 1;
                              if ( v9 )
                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v101 + 8) + 48LL))(v101);
                              v99 = 0;
                              v103 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
                              if ( v103 )
                              {
                                v104 = v103;
                                v99 = 0;
                                if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v103) >= 0 )
                                  v99 = v104;
                              }
                            }
                          }
                          v105 = v91(1, 1, v99);
                          v106 = v114(0, v90, 1, 0, v105, 0);
                          v107 = (_DWORD *)v4[7];
                          if ( v107 )
                            ++*v107;
                          v108 = v120(v121, 4, v106);
                          if ( v108 )
                          {
                            v109 = (_QWORD *)v108;
                            v16 = 0;
                            if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v108) >= 0 )
                              v16 = v109;
LABEL_188:
                            v7 = 2 - (v16 == 0);
                            v17 = v124;
                            if ( !v124 )
                              goto LABEL_22;
                            goto LABEL_21;
                          }
LABEL_187:
                          v16 = 0;
                          goto LABEL_188;
                        }
                        v95 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v93, v94);
                        v9 = (*v93)-- == 1;
                        if ( v9 )
                        {
LABEL_160:
                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v93 + 1) + 48LL))(v93);
                          if ( !v94 )
                            goto LABEL_169;
                          goto LABEL_167;
                        }
                      }
                      else
                      {
                        v95 = 0;
                        if ( !v93 )
                          goto LABEL_169;
                        v9 = (*v93)-- == 1;
                        if ( v9 )
                          goto LABEL_160;
                      }
                      if ( !v94 )
                        goto LABEL_169;
                      goto LABEL_167;
                    }
                    v78 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v76, v77);
                    v9 = (*v76)-- == 1;
                    if ( v9 )
                    {
LABEL_131:
                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v76 + 1) + 48LL))(v76);
                      if ( !v77 )
                        goto LABEL_140;
                      goto LABEL_138;
                    }
                  }
                  else
                  {
                    v78 = 0;
                    if ( !v76 )
                      goto LABEL_140;
                    v9 = (*v76)-- == 1;
                    if ( v9 )
                      goto LABEL_131;
                  }
                  if ( !v77 )
                    goto LABEL_140;
                  goto LABEL_138;
                }
                v60 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v58, v59);
                v9 = (*v58)-- == 1;
                if ( v9 )
                {
LABEL_102:
                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v58 + 1) + 48LL))(v58);
                  if ( !v59 )
                    goto LABEL_111;
                  goto LABEL_109;
                }
              }
              else
              {
                v60 = 0;
                if ( !v58 )
                  goto LABEL_111;
                v9 = (*v58)-- == 1;
                if ( v9 )
                  goto LABEL_102;
              }
              if ( !v59 )
                goto LABEL_111;
              goto LABEL_109;
            }
            v42 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v40, v41);
            v9 = (*v40)-- == 1;
            if ( v9 )
            {
LABEL_73:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
              if ( !v41 )
                goto LABEL_82;
              goto LABEL_80;
            }
          }
          else
          {
            v42 = 0;
            if ( !v40 )
              goto LABEL_82;
            v9 = (*v40)-- == 1;
            if ( v9 )
              goto LABEL_73;
          }
          if ( !v41 )
            goto LABEL_82;
          goto LABEL_80;
        }
        v24 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v22, v23);
        v9 = (*v22)-- == 1;
        if ( v9 )
        {
LABEL_44:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v22 + 1) + 48LL))(v22);
          if ( !v23 )
            goto LABEL_53;
          goto LABEL_51;
        }
      }
      else
      {
        v24 = 0;
        if ( !v22 )
          goto LABEL_53;
        v9 = (*v22)-- == 1;
        if ( v9 )
          goto LABEL_44;
      }
      if ( !v23 )
        goto LABEL_53;
      goto LABEL_51;
    }
  }
LABEL_20:
  v16 = 0;
  v17 = v124;
  if ( !v124 )
    goto LABEL_22;
LABEL_21:
  v9 = (*(_DWORD *)v17)-- == 1;
  if ( v9 )
  {
    (*(void (**)(void))(*(_QWORD *)(v17 + 8) + 48LL))();
    v18 = v125;
    if ( !v125 )
      goto LABEL_24;
    goto LABEL_23;
  }
LABEL_22:
  v18 = v125;
  if ( !v125 )
    goto LABEL_24;
LABEL_23:
  v9 = (*v18)-- == 1;
  if ( v9 )
  {
    (*(void (**)(void))(*((_QWORD *)v18 + 1) + 48LL))();
    if ( v7 == 1 )
      goto LABEL_25;
    goto LABEL_31;
  }
LABEL_24:
  if ( v7 == 1 )
  {
LABEL_25:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_31:
  if ( v16 )
    return v16;
  v16 = *(_QWORD **)(qword_180011940 + 224);
  if ( v16 )
  {
    ++*(_DWORD *)v16;
    return v16;
  }
  return 0;
}


// 0x180010260 CardMasterMergeLogic__refresh_cell_card

void *__fastcall CardMasterMergeLogic__refresh_cell_card(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  void *result; // rax
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v8; // rbx
  __int64 v9; // rdi
  __int64 v10; // rsi
  bool v11; // zf
  __int64 (__fastcall *v12)(__int64, __int64); // rax
  _DWORD *v13; // r8
  __int64 v14; // rax
  int v15; // ebx
  __int64 v16; // rax
  __int64 v17; // rsi
  int v18; // eax
  _DWORD *v19; // rcx
  _DWORD *v20; // rdi
  __int64 v21; // rsi
  __int64 (__fastcall *v22)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v23; // rbp
  __int64 v24; // rbx
  __int64 v25; // r14
  __int64 v26; // rax
  __int64 (__fastcall *v27)(__int64, __int64); // rax
  __int64 v28; // rax
  __int64 v29; // rax
  __int64 v30; // rbx
  int v31; // ebp
  _DWORD *v32; // rcx
  _DWORD *v33; // rcx
  _DWORD *v34; // rcx
  __int64 v35; // rax
  _DWORD *v36; // rsi
  int v37; // edi
  __int64 v38; // rsi
  int v39; // edi
  _DWORD *v40; // rbp
  __int64 v41; // rdi
  __int64 v42; // rsi
  int v43; // r14d
  _BYTE v44[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v45; // [rsp+38h] [rbp-70h]
  _QWORD *v46; // [rsp+48h] [rbp-60h]
  _DWORD *v47; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v48; // [rsp+58h] [rbp-50h]
  _DWORD *v49; // [rsp+60h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180011940 + 8))(v44, 0, 56);
  v45 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v46 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v44, args, 2, &v47) )
    return 0;
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v8 = v48;
  if ( v48 )
    ++*v48;
  v9 = v4[3];
  if ( !v9 )
  {
    v10 = 0;
    if ( !v8 )
      goto LABEL_16;
    v11 = (*v8)-- == 1;
    if ( v11 )
      goto LABEL_10;
LABEL_14:
    if ( !v9 )
      goto LABEL_16;
LABEL_15:
    v11 = (*(_DWORD *)v9)-- == 1;
    if ( !v11 )
      goto LABEL_16;
LABEL_36:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
    goto LABEL_16;
  }
  ++*(_DWORD *)v9;
  if ( !v8 )
  {
    v10 = 0;
    v11 = (*(_DWORD *)v9)-- == 1;
    if ( !v11 )
      goto LABEL_16;
    goto LABEL_36;
  }
  v10 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v8, v9);
  v11 = (*v8)-- == 1;
  if ( !v11 )
    goto LABEL_14;
LABEL_10:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
  if ( v9 )
    goto LABEL_15;
LABEL_16:
  v12 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  v13 = (_DWORD *)v4[4];
  if ( v13 )
    ++*v13;
  v14 = v12(1, 1);
  v15 = 0;
  v16 = v7(0, v10, 1, 0, v14, 0);
  if ( !v16 )
    goto LABEL_63;
  v17 = v16;
  v18 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v16);
  if ( v18 < 0 )
    goto LABEL_63;
  if ( !v18 )
  {
    v11 = (*(_DWORD *)v17)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
    v15 = 0;
    v26 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
    if ( !v26 )
      goto LABEL_63;
    v17 = v26;
    if ( (*(int (__fastcall **)(__int64))(qword_180011940 + 408))(v26) < 0 )
      goto LABEL_63;
  }
  v19 = v49;
  v49 = (_DWORD *)v17;
  if ( v19 )
  {
    v11 = (*v19)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  }
  v20 = v48;
  if ( v48 )
    ++*v48;
  v21 = v4[6];
  if ( v21 )
    ++*(_DWORD *)v21;
  v22 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
  v23 = v47;
  if ( v47 )
    ++*v47;
  v24 = v4[5];
  if ( !v24 )
  {
    v25 = 0;
    if ( !v23 )
      goto LABEL_46;
    v11 = (*v23)-- == 1;
    if ( v11 )
      goto LABEL_33;
LABEL_44:
    if ( !v24 )
      goto LABEL_46;
LABEL_45:
    v11 = (*(_DWORD *)v24)-- == 1;
    if ( !v11 )
      goto LABEL_46;
LABEL_87:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
    goto LABEL_46;
  }
  ++*(_DWORD *)v24;
  if ( !v23 )
  {
    v25 = 0;
    v11 = (*(_DWORD *)v24)-- == 1;
    if ( !v11 )
      goto LABEL_46;
    goto LABEL_87;
  }
  v25 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v23, v24);
  v11 = (*v23)-- == 1;
  if ( !v11 )
    goto LABEL_44;
LABEL_33:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v23 + 1) + 48LL))(v23);
  if ( v24 )
    goto LABEL_45;
LABEL_46:
  v27 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
  if ( v49 )
    ++*v49;
  v28 = v27(1, 1);
  v29 = v22(0, v25, 1, 0, v28, 0);
  v30 = v29;
  if ( v20 && v21 && v29 )
  {
    v31 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 424))(v20, v21, v29);
    v11 = (*v20)-- == 1;
    if ( !v11 )
      goto LABEL_56;
  }
  else
  {
    v31 = -1;
    if ( !v20 )
      goto LABEL_56;
    v11 = (*v20)-- == 1;
    if ( !v11 )
      goto LABEL_56;
  }
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v20 + 1) + 48LL))(v20);
LABEL_56:
  if ( v21 )
  {
    v11 = (*(_DWORD *)v21)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
  }
  if ( v30 )
  {
    v11 = (*(_DWORD *)v30)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
  }
  v15 = 0;
  if ( v31 )
    goto LABEL_63;
  v36 = v49;
  if ( !v49 )
    goto LABEL_63;
  ++*v49;
  v37 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v36);
  v11 = (*v36)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v36 + 1) + 48LL))(v36);
  if ( v37 < 0 )
    goto LABEL_63;
  if ( v37 )
  {
    v38 = *(_QWORD *)(qword_180011940 + 240);
    if ( !v38 )
      goto LABEL_63;
  }
  else
  {
    v38 = *(_QWORD *)(qword_180011940 + 232);
    if ( !v38 )
      goto LABEL_63;
  }
  ++*(_DWORD *)v38;
  v39 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v38);
  v11 = (*(_DWORD *)v38)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v38 + 8) + 48LL))(v38);
  if ( v39 == -1 )
  {
LABEL_63:
    v32 = v47;
    if ( !v47 )
      goto LABEL_66;
    goto LABEL_64;
  }
  if ( v39 )
  {
    v40 = v48;
    if ( v48 )
      ++*v48;
    v41 = v4[8];
    if ( v41 )
      ++*(_DWORD *)v41;
    v42 = v4[7];
    if ( v42 && (++*(_DWORD *)v42, v40) && v41 )
    {
      v43 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180011940 + 424))(v40, v41, v42);
      v11 = (*v40)-- == 1;
      if ( v11 )
LABEL_104:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
    }
    else
    {
      v43 = -1;
      if ( v40 )
      {
        v11 = (*v40)-- == 1;
        if ( v11 )
          goto LABEL_104;
      }
    }
    if ( v41 )
    {
      v11 = (*(_DWORD *)v41)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
    }
    if ( v42 )
    {
      v11 = (*(_DWORD *)v42)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
    }
    if ( v43 )
      goto LABEL_63;
  }
  v15 = -1;
  v32 = v47;
  if ( !v47 )
    goto LABEL_66;
LABEL_64:
  v11 = (*v32)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
LABEL_66:
  v33 = v48;
  if ( v48 && (v11 = *v48 == 1, --*v48, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v33 + 1) + 48LL))();
    v34 = v49;
    if ( !v49 )
    {
LABEL_70:
      v35 = qword_180011940;
      if ( v15 )
        goto LABEL_71;
LABEL_78:
      (*(void (__fastcall **)(__int64))(v35 + 56))(1);
      return 0;
    }
  }
  else
  {
    v34 = v49;
    if ( !v49 )
      goto LABEL_70;
  }
  v11 = (*v34)-- == 1;
  if ( !v11 )
    goto LABEL_70;
  (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
  v35 = qword_180011940;
  if ( !v15 )
    goto LABEL_78;
LABEL_71:
  if ( (*(__int64 (**)(void))(v35 + 296))() )
    (*(void (**)(void))(qword_180011940 + 288))();
  result = *(void **)(qword_180011940 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}


// 0x1800107c0 CardMasterMergeLogic__build_cell_card

void *__fastcall CardMasterMergeLogic__build_cell_card(void *frame, void *args)
{
  _QWORD *v4; // r13
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  _DWORD *v6; // rsi
  __int64 v8; // rax
  __int64 v9; // rbx
  _DWORD *v10; // rcx
  bool v11; // zf
  __int64 v12; // rsi
  __int64 v13; // rax
  __int64 v14; // rax
  _DWORD *v15; // rcx
  __int64 (__fastcall *v16)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v17; // rsi
  __int64 v18; // r12
  __int64 (__fastcall *v19)(__int64, __int64, _DWORD *); // r14
  __int64 (__fastcall *v20)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v21; // rbx
  __int64 v22; // rsi
  __int64 v23; // rdi
  __int64 (__fastcall *v24)(__int64, __int64); // rax
  _DWORD *v25; // r8
  _DWORD *v26; // r9
  __int64 v27; // rax
  __int64 v28; // rax
  _DWORD *v29; // rsi
  __int64 v30; // rdi
  int v31; // eax
  __int64 v32; // rax
  __int64 v33; // rax
  _DWORD *v34; // rcx
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v36; // rsi
  __int64 v37; // r12
  __int64 (__fastcall *v38)(__int64, __int64, _DWORD *); // r15
  __int64 (__fastcall *v39)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v40; // rbx
  __int64 v41; // rsi
  __int64 v42; // rdi
  __int64 (__fastcall *v43)(__int64, __int64); // rax
  _DWORD *v44; // r8
  _DWORD *v45; // r9
  __int64 v46; // rax
  __int64 v47; // rax
  _DWORD *v48; // rsi
  __int64 v49; // rdi
  int v50; // eax
  __int64 v51; // rax
  __int64 v52; // rax
  _DWORD *v53; // rcx
  __int64 (__fastcall *v54)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v55; // rdi
  __int64 v56; // rsi
  __int64 (__fastcall *v57)(__int64, __int64); // rax
  __int64 v58; // rax
  __int64 v59; // rax
  __int64 v60; // rsi
  __int64 v61; // rax
  __int64 v62; // r12
  __int64 v63; // rax
  __int64 v64; // rcx
  __int64 (__fastcall *v65)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v66; // rbx
  __int64 v67; // rsi
  __int64 v68; // rdi
  __int64 (__fastcall *v69)(__int64, __int64); // rsi
  _DWORD *v70; // r8
  __int64 v71; // rax
  __int64 v72; // rax
  __int64 v73; // rax
  __int64 v74; // rcx
  __int64 v75; // rcx
  _DWORD *v76; // rcx
  _DWORD *v77; // rcx
  _DWORD *v78; // rcx
  _DWORD *v79; // rcx
  __int64 v80; // rcx
  __int64 v81; // [rsp+38h] [rbp-A0h]
  char v82[8]; // [rsp+40h] [rbp-98h] BYREF
  __int64 v83; // [rsp+48h] [rbp-90h]
  _QWORD *v84; // [rsp+58h] [rbp-80h]
  __int64 v85; // [rsp+60h] [rbp-78h] BYREF
  __int64 v86; // [rsp+68h] [rbp-70h]
  _DWORD *v87; // [rsp+70h] [rbp-68h]
  _DWORD *v88; // [rsp+78h] [rbp-60h]
  _DWORD *v89; // [rsp+80h] [rbp-58h]
  _DWORD *v90; // [rsp+88h] [rbp-50h]
  __int64 v91; // [rsp+90h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v82, 0, 88);
  v83 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v84 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v82, args, 2, &v85) )
    return 0;
  v6 = 0;
  v8 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(2, 0);
  LODWORD(v9) = 1;
  if ( !v8 )
  {
LABEL_126:
    v74 = v85;
    if ( !v85 )
      goto LABEL_135;
    goto LABEL_127;
  }
  v10 = v87;
  v87 = (_DWORD *)v8;
  if ( v10 )
  {
    v11 = (*v10)-- == 1;
    if ( v11 )
    {
      (*(void (**)(void))(*((_QWORD *)v10 + 1) + 48LL))();
      v12 = v86;
      if ( v86 )
        goto LABEL_10;
      goto LABEL_125;
    }
  }
  v12 = v86;
  if ( !v86 )
  {
LABEL_125:
    v6 = 0;
    goto LABEL_126;
  }
LABEL_10:
  ++*(_DWORD *)v12;
  v13 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v12);
  if ( !v13 )
    goto LABEL_134;
  v81 = v13;
  v11 = (*(_DWORD *)v12)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
LABEL_14:
  v14 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v81);
  if ( v14 )
  {
    v15 = v88;
    v88 = (_DWORD *)v14;
    if ( v15 )
    {
      v11 = (*v15)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
    }
    v16 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v17 = v4[3];
    if ( v17 )
    {
      ++*(_DWORD *)v17;
      v18 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v82, v17, 1);
      v11 = (*(_DWORD *)v17)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
    }
    else
    {
      v18 = 0;
    }
    v19 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
    v20 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v21 = v88;
    if ( v88 )
      ++*v88;
    v22 = v4[4];
    if ( v22 )
    {
      ++*(_DWORD *)v22;
      if ( !v21 )
      {
        v23 = 0;
        v11 = (*(_DWORD *)v22)-- == 1;
        if ( !v11 )
          goto LABEL_33;
        goto LABEL_42;
      }
      v23 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v21, v22);
      v11 = (*v21)-- == 1;
      if ( v11 )
        goto LABEL_27;
    }
    else
    {
      v23 = 0;
      if ( !v21 )
        goto LABEL_33;
      v11 = (*v21)-- == 1;
      if ( v11 )
      {
LABEL_27:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v21 + 1) + 48LL))(v21);
        if ( !v22 )
          goto LABEL_33;
LABEL_32:
        v11 = (*(_DWORD *)v22)-- == 1;
        if ( !v11 )
          goto LABEL_33;
LABEL_42:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
        goto LABEL_33;
      }
    }
    if ( v22 )
      goto LABEL_32;
LABEL_33:
    v24 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
    v25 = (_DWORD *)v4[5];
    if ( v25 )
      ++*v25;
    v26 = (_DWORD *)v4[6];
    if ( v26 )
      ++*v26;
    v27 = v24(1, 2);
    v28 = v20(0, v23, 1, 0, v27, 0);
    v29 = 0;
    if ( v28 )
    {
      v30 = v28;
      v31 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v28);
      if ( v31 < 0 )
        goto LABEL_47;
      if ( v31 )
      {
        v29 = (_DWORD *)v30;
        goto LABEL_48;
      }
      v11 = (*(_DWORD *)v30)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
      v29 = (_DWORD *)v4[6];
      if ( !v29 || (++*v29, (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v29) < 0) )
LABEL_47:
        v29 = 0;
    }
LABEL_48:
    LODWORD(v9) = 1;
    v32 = v19(1, 1, v29);
    v33 = v16(0, v18, 1, 0, v32, 0);
    if ( !v33 )
      goto LABEL_131;
    v34 = v89;
    v89 = (_DWORD *)v33;
    if ( v34 )
    {
      v11 = (*v34)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
    }
    v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v36 = v4[3];
    if ( v36 )
    {
      ++*(_DWORD *)v36;
      v37 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v82, v36, 1);
      v11 = (*(_DWORD *)v36)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
    }
    else
    {
      v37 = 0;
    }
    v38 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *))(qword_180011940 + 40);
    v39 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v40 = v88;
    if ( v88 )
      ++*v88;
    v41 = v4[4];
    if ( v41 )
    {
      ++*(_DWORD *)v41;
      if ( !v40 )
      {
        v42 = 0;
        v11 = (*(_DWORD *)v41)-- == 1;
        if ( !v11 )
          goto LABEL_67;
        goto LABEL_76;
      }
      v42 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v40, v41);
      v11 = (*v40)-- == 1;
      if ( v11 )
        goto LABEL_61;
    }
    else
    {
      v42 = 0;
      if ( !v40 )
        goto LABEL_67;
      v11 = (*v40)-- == 1;
      if ( v11 )
      {
LABEL_61:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
        if ( !v41 )
        {
LABEL_67:
          v43 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
          v44 = (_DWORD *)v4[7];
          if ( v44 )
            ++*v44;
          v45 = (_DWORD *)v4[6];
          if ( v45 )
            ++*v45;
          v46 = v43(1, 2);
          v47 = v39(0, v42, 1, 0, v46, 0);
          v48 = 0;
          if ( !v47 )
            goto LABEL_82;
          v49 = v47;
          v50 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v47);
          if ( v50 >= 0 )
          {
            if ( v50 )
            {
              v48 = (_DWORD *)v49;
              goto LABEL_82;
            }
            v11 = (*(_DWORD *)v49)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
            v48 = (_DWORD *)v4[6];
            if ( v48 )
            {
              ++*v48;
              if ( (*(int (__fastcall **)(_DWORD *))(qword_180011940 + 408))(v48) >= 0 )
                goto LABEL_82;
            }
          }
          v48 = 0;
LABEL_82:
          LODWORD(v9) = 1;
          v51 = v38(1, 1, v48);
          v52 = v35(0, v37, 1, 0, v51, 0);
          if ( !v52 )
            goto LABEL_131;
          v53 = v90;
          v90 = (_DWORD *)v52;
          if ( v53 )
          {
            v11 = (*v53)-- == 1;
            if ( v11 )
              (*(void (**)(void))(*((_QWORD *)v53 + 1) + 48LL))();
          }
          v54 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
          v55 = v4[8];
          if ( v55 )
          {
            ++*(_DWORD *)v55;
            v56 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v82, v55, 1);
            v11 = (*(_DWORD *)v55)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
          }
          else
          {
            v56 = 0;
          }
          v57 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
          if ( v90 )
            ++*v90;
          LODWORD(v9) = 1;
          v58 = v57(1, 1);
          v59 = v54(0, v56, 1, 0, v58, 0);
          if ( !v59 )
            goto LABEL_131;
          v60 = v59;
          v61 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v59);
          if ( !v61 )
            goto LABEL_131;
          v62 = v61;
          v11 = (*(_DWORD *)v60)-- == 1;
          if ( v11 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v60 + 8) + 48LL))(v60);
          while ( 1 )
          {
            v63 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 112))(v62);
            if ( !v63 )
            {
              v9 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
LABEL_122:
              v11 = (*(_DWORD *)v62)-- == 1;
              if ( v11 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
              if ( (_DWORD)v9 )
                goto LABEL_131;
              goto LABEL_14;
            }
            v64 = v91;
            v91 = v63;
            if ( v64 )
            {
              v11 = (*(_DWORD *)v64)-- == 1;
              if ( v11 )
                (*(void (**)(void))(*(_QWORD *)(v64 + 8) + 48LL))();
            }
            v65 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
            v66 = v87;
            if ( v87 )
              ++*v87;
            v67 = v4[9];
            if ( v67 )
            {
              ++*(_DWORD *)v67;
              if ( !v66 )
              {
                v68 = 0;
                v11 = (*(_DWORD *)v67)-- == 1;
                if ( !v11 )
                  goto LABEL_114;
                goto LABEL_113;
              }
              v68 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v66, v67);
              v11 = (*v66)-- == 1;
              if ( v11 )
                goto LABEL_105;
            }
            else
            {
              v68 = 0;
              if ( !v66 )
                goto LABEL_114;
              v11 = (*v66)-- == 1;
              if ( v11 )
              {
LABEL_105:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v66 + 1) + 48LL))(v66);
                if ( !v67 )
                  goto LABEL_114;
LABEL_106:
                v11 = (*(_DWORD *)v67)-- == 1;
                if ( !v11 )
                  goto LABEL_114;
LABEL_113:
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
                goto LABEL_114;
              }
            }
            if ( v67 )
              goto LABEL_106;
LABEL_114:
            v69 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
            v70 = (_DWORD *)v4[5];
            if ( v70 )
              ++*v70;
            if ( v89 )
              ++*v89;
            LODWORD(v9) = 1;
            v71 = v69(3, 1);
            v72 = ((__int64 (__fastcall *)(__int64, __int64, __int64))v69)(1, 1, v71);
            v73 = v65(0, v68, 1, 0, v72, 0);
            if ( !v73 )
              goto LABEL_122;
            v11 = (*(_DWORD *)v73)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v73 + 8) + 48LL))(v73);
          }
        }
        goto LABEL_66;
      }
    }
    if ( !v41 )
      goto LABEL_67;
LABEL_66:
    v11 = (*(_DWORD *)v41)-- == 1;
    if ( !v11 )
      goto LABEL_67;
LABEL_76:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
    goto LABEL_67;
  }
  v9 = (*(__int64 (**)(void))(qword_180011940 + 296))() != 0;
LABEL_131:
  v11 = (*(_DWORD *)v81)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*(_QWORD *)(v81 + 8) + 48LL))();
  if ( (_DWORD)v9 )
  {
LABEL_134:
    v6 = 0;
    v74 = v85;
    if ( !v85 )
      goto LABEL_135;
  }
  else
  {
    v6 = v87;
    if ( v87 )
      ++*v87;
    LODWORD(v9) = 2;
    if ( !v6 )
      LODWORD(v9) = 1;
    v74 = v85;
    if ( !v85 )
    {
LABEL_135:
      v75 = v86;
      if ( !v86 )
        goto LABEL_138;
      goto LABEL_136;
    }
  }
LABEL_127:
  v11 = (*(_DWORD *)v74)-- == 1;
  if ( !v11 )
    goto LABEL_135;
  (*(void (**)(void))(*(_QWORD *)(v74 + 8) + 48LL))();
  v75 = v86;
  if ( !v86 )
    goto LABEL_138;
LABEL_136:
  v11 = (*(_DWORD *)v75)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*(_QWORD *)(v75 + 8) + 48LL))();
LABEL_138:
  v76 = v87;
  if ( v87 )
  {
    v11 = (*v87)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v76 + 1) + 48LL))();
  }
  v77 = v88;
  if ( v88 )
  {
    v11 = (*v88)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v77 + 1) + 48LL))();
  }
  v78 = v89;
  if ( v89 )
  {
    v11 = (*v89)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v78 + 1) + 48LL))();
  }
  v79 = v90;
  if ( v90 && (v11 = *v90 == 1, --*v90, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v79 + 1) + 48LL))();
    v80 = v91;
    if ( !v91 )
      goto LABEL_152;
  }
  else
  {
    v80 = v91;
    if ( !v91 )
      goto LABEL_152;
  }
  v11 = (*(_DWORD *)v80)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*(_QWORD *)(v80 + 8) + 48LL))();
LABEL_152:
  if ( (_DWORD)v9 == 1 )
  {
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
  }
  else
  {
    if ( v6 )
      return v6;
    v6 = *(_DWORD **)(qword_180011940 + 224);
    if ( v6 )
    {
      ++*v6;
      return v6;
    }
  }
  return 0;
}


// 0x1800110e0 CardMasterMergeLogic__as_score_map

void *__fastcall CardMasterMergeLogic__as_score_map(void *frame, void *args)
{
  _QWORD *v4; // rbx
  unsigned int (__fastcall *v5)(char *, void *, __int64, __int64 *); // rax
  __int64 (__fastcall *v6)(char *, __int64); // rax
  _DWORD *v7; // r9
  __int64 v8; // rax
  int v9; // ebp
  __int64 v10; // rsi
  int v11; // edi
  bool v12; // zf
  __int64 (__fastcall *v13)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v14; // rsi
  __int64 v15; // r15
  _QWORD *v16; // rsi
  bool v17; // cf
  __int64 (__fastcall *v18)(__int64, __int64, _DWORD *, __int64); // rdi
  _DWORD *v19; // rsi
  __int64 v20; // rbp
  __int64 v21; // rbx
  __int64 v22; // rax
  __int64 v23; // rax
  __int64 v24; // rdi
  int v25; // esi
  _QWORD *v26; // r12
  __int64 v27; // rax
  __int64 (__fastcall *v28)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  _DWORD *v29; // rbp
  __int64 v30; // rdi
  int v31; // eax
  __int64 v32; // rbx
  __int64 v33; // rcx
  _DWORD *v34; // rcx
  _QWORD *v35; // r15
  __int64 v36; // rax
  _DWORD *v37; // rdi
  __int64 v38; // rax
  _DWORD *v39; // rcx
  __int64 (__fastcall *v40)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v41; // rbx
  __int64 v42; // rdi
  __int64 (__fastcall *v43)(__int64, __int64); // rax
  __int64 v44; // rax
  __int64 v45; // rax
  __int64 v46; // rdi
  __int64 v47; // rbx
  int v48; // ebp
  _DWORD *v49; // rcx
  _DWORD *v50; // rcx
  __int64 v51; // rax
  __int64 v52; // rdi
  __int64 v53; // rax
  __int64 v54; // rbp
  _DWORD *v55; // rcx
  _DWORD *v56; // rcx
  __int64 (__fastcall *v57)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v58; // rbx
  __int64 v59; // rdi
  __int64 (__fastcall *v60)(__int64, __int64); // rax
  __int64 v61; // rax
  __int64 v62; // rax
  __int64 v63; // rdi
  _DWORD *v64; // rbx
  int v65; // ebp
  _DWORD *v66; // rcx
  _DWORD *v67; // rcx
  __int64 v69; // [rsp+30h] [rbp-98h] BYREF
  _DWORD *v70; // [rsp+38h] [rbp-90h]
  _DWORD *v71; // [rsp+40h] [rbp-88h]
  _DWORD *v72; // [rsp+48h] [rbp-80h]
  char v73[8]; // [rsp+50h] [rbp-78h] BYREF
  __int64 v74; // [rsp+58h] [rbp-70h]
  _QWORD *v75; // [rsp+68h] [rbp-60h]
  __int64 v76; // [rsp+70h] [rbp-58h] BYREF
  _DWORD *v77; // [rsp+78h] [rbp-50h]
  _DWORD *v78; // [rsp+80h] [rbp-48h] BYREF
  _DWORD *v79; // [rsp+88h] [rbp-40h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180011940 + 8))(v73, 0, 48);
  v74 = (*(__int64 (**)(void))(qword_180011940 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v75 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, __int64 *))(qword_180011940 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v73, args, 2, &v76) )
    return 0;
  v6 = *(__int64 (__fastcall **)(char *, __int64))(qword_180011940 + 64);
  if ( v77 )
    ++*v77;
  v7 = (_DWORD *)v4[3];
  if ( v7 )
    ++*v7;
  v8 = v6(v73, 8);
  v9 = 1;
  if ( v8 )
  {
    v10 = v8;
    v11 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v8);
    v12 = (*(_DWORD *)v10)-- == 1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
      if ( v11 == -1 )
        goto LABEL_38;
    }
    else if ( v11 == -1 )
    {
      goto LABEL_38;
    }
    if ( v11 )
    {
      v16 = (_QWORD *)(*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(3, 0);
      v17 = v16 == 0;
LABEL_136:
      v9 = 2 - v17;
      goto LABEL_137;
    }
    v13 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
    v14 = v4[4];
    if ( v14 )
    {
      ++*(_DWORD *)v14;
      v15 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v73, v14, 1);
      v12 = (*(_DWORD *)v14)-- == 1;
      if ( v12 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
    }
    else
    {
      v15 = 0;
    }
    v18 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_180011940 + 40);
    v19 = v77;
    if ( v77 )
      ++*v77;
    v20 = v4[5];
    if ( v20 )
    {
      ++*(_DWORD *)v20;
      v21 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v73, v20, 1);
      v12 = (*(_DWORD *)v20)-- == 1;
      if ( v12 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
    }
    else
    {
      v21 = 0;
    }
    v9 = 1;
    v22 = v18(1, 2, v19, v21);
    v16 = 0;
    v23 = v13(0, v15, 1, 0, v22, 0);
    if ( !v23 )
    {
LABEL_137:
      v33 = v76;
      if ( !v76 )
        goto LABEL_138;
      goto LABEL_39;
    }
    v24 = v23;
    v25 = (*(__int64 (__fastcall **)(__int64))(qword_180011940 + 408))(v23);
    v12 = (*(_DWORD *)v24)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
    if ( v25 != -1 )
    {
      if ( v25 )
      {
        v35 = v75;
        (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180011940 + 8))(&v69, 0, 24);
        v69 = 0;
        v36 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(3, 0);
        if ( v36 )
        {
          v16 = (_QWORD *)v36;
          v37 = v77;
          if ( !v77 )
            goto LABEL_71;
          ++*v77;
          v70 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 400))(v37);
          v12 = (*v37)-- == 1;
          if ( v12 )
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v37 + 1) + 48LL))(v37);
          if ( !v70 )
            goto LABEL_71;
          v38 = (*(__int64 (**)(void))(qword_180011940 + 112))();
          if ( v38 )
          {
            while ( 1 )
            {
              v39 = v71;
              v71 = (_DWORD *)v38;
              if ( v39 )
              {
                v12 = (*v39)-- == 1;
                if ( v12 )
                  (*(void (**)(void))(*((_QWORD *)v39 + 1) + 48LL))();
              }
              ++*(_DWORD *)v16;
              v40 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
              v41 = v35[6];
              if ( v41 )
              {
                ++*(_DWORD *)v41;
                v42 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v73, v41, 1);
                v12 = (*(_DWORD *)v41)-- == 1;
                if ( v12 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
              }
              else
              {
                v42 = 0;
              }
              v43 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
              if ( v71 )
                ++*v71;
              v44 = v43(1, 1);
              v45 = v40(0, v42, 1, 0, v44, 0);
              v46 = v45;
              v47 = v35[7];
              v48 = -1;
              if ( v47 )
              {
                ++*(_DWORD *)v47;
                if ( v45 )
                  v48 = (*(__int64 (__fastcall **)(_QWORD *, __int64, __int64))(qword_180011940 + 424))(v16, v45, v47);
              }
              v12 = (*(_DWORD *)v16)-- == 1;
              if ( v12 )
                (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
              if ( v46 )
              {
                v12 = (*(_DWORD *)v46)-- == 1;
                if ( v12 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
              }
              if ( v47 )
              {
                v12 = (*(_DWORD *)v47)-- == 1;
                if ( v12 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
              }
              if ( v48 == -1 )
                break;
              v38 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v70);
              if ( !v38 )
                goto LABEL_70;
            }
LABEL_132:
            v12 = (*(_DWORD *)v16)-- == 1;
            if ( v12 )
              (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
            goto LABEL_134;
          }
LABEL_70:
          if ( (*(__int64 (**)(void))(qword_180011940 + 296))() )
          {
LABEL_71:
            v12 = (*(_DWORD *)v16)-- == 1;
            if ( v12 )
              (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
            v16 = 0;
          }
          v49 = v70;
          if ( v70 )
          {
            v12 = (*v70)-- == 1;
            if ( v12 )
              (*(void (**)(void))(*((_QWORD *)v49 + 1) + 48LL))();
          }
          v50 = v71;
          if ( !v71 )
            goto LABEL_135;
LABEL_128:
          v12 = (*v50)-- == 1;
          if ( v12 )
            (*(void (**)(void))(*((_QWORD *)v50 + 1) + 48LL))();
          goto LABEL_135;
        }
      }
      else
      {
        v26 = v75;
        (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180011940 + 8))(&v69, 0, 32);
        v69 = 0;
        v27 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180011940 + 40))(3, 0);
        if ( v27 )
        {
          v16 = (_QWORD *)v27;
          v28 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180011940 + 48);
          v29 = v77;
          if ( v77 )
            ++*v77;
          v30 = v26[8];
          if ( v30 )
          {
            v31 = *(_DWORD *)v30 + 1;
            *(_DWORD *)v30 = v31;
            if ( !v29 )
            {
              v32 = 0;
              *(_DWORD *)v30 = v31 - 1;
              if ( v31 != 1 )
                goto LABEL_84;
              goto LABEL_83;
            }
            v32 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180011940 + 384))(v29, v30);
            v12 = (*v29)-- == 1;
            if ( v12 )
            {
LABEL_36:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v29 + 1) + 48LL))(v29);
              if ( !v30 )
                goto LABEL_84;
LABEL_82:
              v12 = (*(_DWORD *)v30)-- == 1;
              if ( v12 )
LABEL_83:
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
LABEL_84:
              v51 = v28(0, v32, 0, 0, 0, 0);
              if ( v51 )
              {
                v52 = v51;
                v70 = (_DWORD *)(*(__int64 (__fastcall **)(__int64))(qword_180011940 + 400))(v51);
                v12 = (*(_DWORD *)v52)-- == 1;
                if ( v12 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v52 + 8) + 48LL))(v52);
                if ( v70 )
                {
                  v53 = (*(__int64 (**)(void))(qword_180011940 + 112))();
                  v54 = qword_180011940;
                  if ( v53 )
                  {
                    while ( (*(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(v54 + 152))(
                              v73,
                              v53,
                              2,
                              &v78) != -1
                         && v78 )
                    {
                      v55 = v71;
                      v71 = v78;
                      if ( v55 )
                      {
                        v12 = (*v55)-- == 1;
                        if ( v12 )
                          (*(void (**)(void))(*((_QWORD *)v55 + 1) + 48LL))();
                      }
                      if ( !v79 )
                        break;
                      v56 = v72;
                      v72 = v79;
                      if ( v56 )
                      {
                        v12 = (*v56)-- == 1;
                        if ( v12 )
                          (*(void (**)(void))(*((_QWORD *)v56 + 1) + 48LL))();
                      }
                      ++*(_DWORD *)v16;
                      v57 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180011940 + 48);
                      v58 = v26[6];
                      if ( v58 )
                      {
                        ++*(_DWORD *)v58;
                        v59 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180011940 + 96))(v73, v58, 1);
                        v12 = (*(_DWORD *)v58)-- == 1;
                        if ( v12 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
                      }
                      else
                      {
                        v59 = 0;
                      }
                      v60 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180011940 + 40);
                      if ( v71 )
                        ++*v71;
                      v61 = v60(1, 1);
                      v62 = v57(0, v59, 1, 0, v61, 0);
                      v63 = v62;
                      v64 = v72;
                      v65 = -1;
                      if ( v72 )
                      {
                        ++*v72;
                        if ( v62 )
                          v65 = (*(__int64 (__fastcall **)(_QWORD *, __int64, _DWORD *))(qword_180011940 + 424))(
                                  v16,
                                  v62,
                                  v64);
                      }
                      v12 = (*(_DWORD *)v16)-- == 1;
                      if ( v12 )
                        (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
                      if ( v63 )
                      {
                        v12 = (*(_DWORD *)v63)-- == 1;
                        if ( v12 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
                      }
                      if ( v64 )
                      {
                        v12 = (*v64)-- == 1;
                        if ( v12 )
                          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v64 + 1) + 48LL))(v64);
                      }
                      if ( v65 == -1 )
                        goto LABEL_132;
                      v53 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180011940 + 112))(v70);
                      v54 = qword_180011940;
                      if ( !v53 )
                        goto LABEL_117;
                    }
LABEL_121:
                    v66 = v70;
                    if ( v70 )
                    {
                      v12 = (*v70)-- == 1;
                      if ( v12 )
                        (*(void (**)(void))(*((_QWORD *)v66 + 1) + 48LL))();
                    }
                    v67 = v71;
                    if ( v71 )
                    {
                      v12 = (*v71)-- == 1;
                      if ( v12 )
                        (*(void (**)(void))(*((_QWORD *)v67 + 1) + 48LL))();
                    }
                    v50 = v72;
                    if ( !v72 )
                      goto LABEL_135;
                    goto LABEL_128;
                  }
LABEL_117:
                  if ( !(*(__int64 (**)(void))(v54 + 296))() )
                    goto LABEL_121;
                }
              }
              v12 = (*(_DWORD *)v16)-- == 1;
              if ( v12 )
                (*(void (__fastcall **)(_QWORD *))(v16[1] + 48LL))(v16);
              v16 = 0;
              goto LABEL_121;
            }
          }
          else
          {
            v32 = 0;
            if ( !v29 )
              goto LABEL_84;
            v12 = (*v29)-- == 1;
            if ( v12 )
              goto LABEL_36;
          }
          if ( !v30 )
            goto LABEL_84;
          goto LABEL_82;
        }
      }
LABEL_134:
      v16 = 0;
LABEL_135:
      v17 = v16 == 0;
      goto LABEL_136;
    }
  }
LABEL_38:
  v16 = 0;
  v33 = v76;
  if ( !v76 )
    goto LABEL_138;
LABEL_39:
  v12 = (*(_DWORD *)v33)-- == 1;
  if ( v12 )
  {
    (*(void (**)(void))(*(_QWORD *)(v33 + 8) + 48LL))();
    v34 = v77;
    if ( !v77 )
      goto LABEL_140;
    goto LABEL_139;
  }
LABEL_138:
  v34 = v77;
  if ( !v77 )
    goto LABEL_140;
LABEL_139:
  v12 = (*v34)-- == 1;
  if ( v12 )
  {
    (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
    if ( v9 == 1 )
      goto LABEL_141;
    goto LABEL_145;
  }
LABEL_140:
  if ( v9 == 1 )
  {
LABEL_141:
    (*(void (__fastcall **)(__int64))(qword_180011940 + 56))(1);
    return 0;
  }
LABEL_145:
  if ( v16 )
    return v16;
  v16 = *(_QWORD **)(qword_180011940 + 224);
  if ( v16 )
  {
    ++*(_DWORD *)v16;
    return v16;
  }
  return 0;
}
