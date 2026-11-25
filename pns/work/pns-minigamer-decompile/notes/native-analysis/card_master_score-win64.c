// 0x180001180 CardMasterScoreConfig_from_content

void *__fastcall CardMasterScoreConfig_from_content(void *frame, void *args)
{
  __int64 v4; // rbp
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rdi
  int v7; // ebx
  __int64 *v8; // rbp
  int v9; // eax
  _DWORD *v10; // rcx
  bool v11; // zf
  __int64 (__fastcall *v12)(_QWORD, __int64, __int64, __int64, __int64, __int64); // r15
  __int64 v13; // rsi
  __int64 v14; // r14
  _DWORD *v15; // rsi
  __int64 v16; // rax
  _DWORD *v17; // rcx
  _DWORD *v18; // rcx
  __int64 (__fastcall *v19)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v20)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v21; // rdi
  __int64 v22; // rbx
  __int64 v23; // rsi
  __int64 (__fastcall *v24)(__int64, __int64); // rax
  _DWORD *v25; // r8
  __int64 v26; // rax
  __int64 v27; // rax
  _DWORD *v28; // r9
  __int64 v29; // rsi
  __int64 (__fastcall *v30)(__int64, __int64); // rax
  _DWORD *v31; // r8
  _DWORD *v32; // r9
  __int64 v33; // rax
  __int64 v34; // rax
  _DWORD *v35; // rcx
  __int64 (__fastcall *v36)(_QWORD, __int64, __int64, __int64, __int64, __int64); // r15
  __int64 v37; // rsi
  __int64 v38; // r14
  __int64 (__fastcall *v39)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v40)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v41; // rdi
  __int64 v42; // rbx
  __int64 v43; // rsi
  __int64 (__fastcall *v44)(__int64, __int64); // rax
  _DWORD *v45; // r8
  __int64 v46; // rax
  __int64 v47; // rax
  _DWORD *v48; // r9
  __int64 v49; // rsi
  __int64 (__fastcall *v50)(__int64, __int64); // rax
  _DWORD *v51; // r8
  _DWORD *v52; // r9
  __int64 v53; // rax
  __int64 v54; // rax
  _DWORD *v55; // rcx
  __int64 (__fastcall *v56)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v57; // rsi
  __int64 v58; // rax
  __int64 (__fastcall *v59)(__int64, __int64, __int64); // r13
  __int64 (__fastcall *v60)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v61; // rsi
  __int64 v62; // rdi
  __int64 v63; // rsi
  __int64 v64; // r15
  __int64 (__fastcall *v65)(__int64, __int64); // rax
  _DWORD *v66; // r8
  __int64 v67; // rax
  __int64 v68; // rax
  __int64 v69; // rax
  __int64 v70; // rax
  _DWORD *v71; // rcx
  __int64 v72; // rax
  __int64 (__fastcall *v73)(_QWORD, _DWORD *, _QWORD, __int64, _QWORD, __int64); // rcx
  _DWORD *v74; // r12
  __int64 (__fastcall *v75)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *); // rdx
  _DWORD *v76; // r15
  __int64 (__fastcall *v77)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v78; // rbx
  __int64 v79; // rsi
  __int64 (__fastcall *v80)(__int64, __int64); // rax
  _DWORD *v81; // r8
  __int64 v82; // rax
  __int64 v83; // rax
  _DWORD *v84; // r13
  __int64 (__fastcall *v85)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v86; // rbx
  __int64 v87; // rsi
  __int64 (__fastcall *v88)(__int64, __int64); // rax
  _DWORD *v89; // r8
  __int64 v90; // rax
  __int64 v91; // rbx
  _DWORD *v92; // r14
  _DWORD *v93; // rsi
  int v94; // eax
  __int64 (__fastcall *v95)(_QWORD, _QWORD, _QWORD, _QWORD, _QWORD, _QWORD); // rdi
  __int64 v96; // rsi
  __int64 v97; // rcx
  __int64 v98; // rax
  __int64 v99; // rdi
  __int64 v100; // rsi
  __int64 v101; // rbp
  __int64 v102; // rax
  _DWORD *v103; // rcx
  _DWORD *v104; // rcx
  _DWORD *v105; // rcx
  __int64 v107; // rbp
  __int64 v108; // rax
  __int64 v109; // rax
  __int64 v110; // rbp
  __int64 v111; // [rsp+20h] [rbp-D8h]
  __int64 v112; // [rsp+20h] [rbp-D8h]
  __int64 v113; // [rsp+48h] [rbp-B0h]
  __int64 (__fastcall *v114)(_QWORD, _DWORD *, _QWORD, __int64, _QWORD, __int64); // [rsp+48h] [rbp-B0h]
  _BYTE v115[8]; // [rsp+50h] [rbp-A8h] BYREF
  __int64 v116; // [rsp+58h] [rbp-A0h]
  __int64 v117; // [rsp+68h] [rbp-90h]
  _DWORD *v118; // [rsp+70h] [rbp-88h] BYREF
  _DWORD *v119; // [rsp+78h] [rbp-80h]
  _DWORD *v120; // [rsp+80h] [rbp-78h]
  _DWORD *v121; // [rsp+88h] [rbp-70h]
  _DWORD *v122; // [rsp+90h] [rbp-68h]
  __int64 (__fastcall *v123)(_QWORD, _QWORD, _QWORD, _QWORD, _QWORD, _QWORD); // [rsp+A0h] [rbp-58h]
  __int64 v124; // [rsp+A8h] [rbp-50h]
  __int64 (__fastcall *v125)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *); // [rsp+B0h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180004F70 + 8))(v115, 0, 72);
  v116 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v117 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v115, args, 2, &v118) )
    return 0;
  v6 = v119;
  v7 = 1;
  if ( !v119 )
    goto LABEL_17;
  v8 = (__int64 *)(v4 + 24);
  ++*v119;
  v9 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 408))(v6);
  if ( v9 < 0 )
    goto LABEL_17;
  if ( !v9 )
  {
    v11 = (*v6)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v6 + 1) + 48LL))(v6);
    v15 = 0;
    v16 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180004F70 + 40))(3, 0);
    if ( !v16 )
      goto LABEL_140;
    v6 = (_DWORD *)v16;
    if ( (*(int (__fastcall **)(__int64))(qword_180004F70 + 408))(v16) < 0 )
    {
LABEL_17:
      v15 = 0;
      v17 = v118;
      if ( !v118 )
        goto LABEL_141;
      goto LABEL_18;
    }
  }
  v10 = v119;
  v119 = v6;
  if ( v10 )
  {
    v11 = (*v10)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v10 + 1) + 48LL))();
  }
  v12 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180004F70 + 48);
  v13 = *v8;
  if ( *v8 )
  {
    ++*(_DWORD *)v13;
    v14 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v13, 1);
    v11 = (*(_DWORD *)v13)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
  }
  else
  {
    v14 = 0;
  }
  v19 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v20 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v21 = v119;
  if ( v119 )
    ++*v119;
  v22 = v8[1];
  if ( !v22 )
  {
    v23 = 0;
    if ( !v21 )
      goto LABEL_33;
    v11 = (*v21)-- == 1;
    if ( v11 )
      goto LABEL_27;
LABEL_31:
    if ( !v22 )
      goto LABEL_33;
LABEL_32:
    v11 = (*(_DWORD *)v22)-- == 1;
    if ( !v11 )
      goto LABEL_33;
LABEL_49:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
    goto LABEL_33;
  }
  ++*(_DWORD *)v22;
  if ( !v21 )
  {
    v23 = 0;
    v11 = (*(_DWORD *)v22)-- == 1;
    if ( !v11 )
      goto LABEL_33;
    goto LABEL_49;
  }
  v23 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v21, v22);
  v11 = (*v21)-- == 1;
  if ( !v11 )
    goto LABEL_31;
LABEL_27:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v21 + 1) + 48LL))(v21);
  if ( v22 )
    goto LABEL_32;
LABEL_33:
  v24 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v25 = (_DWORD *)v8[2];
  if ( v25 )
    ++*v25;
  v26 = v24(1, 1);
  v27 = v20(0, v23, 1, 0, v26, 0);
  v28 = (_DWORD *)v8[3];
  if ( v28 )
    ++*v28;
  v29 = v19(1, 2, v27);
  v30 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v31 = (_DWORD *)v8[4];
  if ( v31 )
    ++*v31;
  v32 = (_DWORD *)v8[5];
  if ( v32 )
    ++*v32;
  v7 = 1;
  v33 = v30(3, 1);
  v111 = v29;
  v15 = 0;
  v34 = v12(0, v14, 1, 1, v111, v33);
  if ( !v34 )
    goto LABEL_140;
  v35 = v120;
  v120 = (_DWORD *)v34;
  if ( v35 )
  {
    v11 = (*v35)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v35 + 1) + 48LL))();
  }
  v36 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180004F70 + 48);
  v37 = *v8;
  if ( *v8 )
  {
    ++*(_DWORD *)v37;
    v38 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v37, 1);
    v11 = (*(_DWORD *)v37)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
  }
  else
  {
    v38 = 0;
  }
  v39 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v40 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v41 = v119;
  if ( v119 )
    ++*v119;
  v42 = v8[1];
  if ( !v42 )
  {
    v43 = 0;
    if ( !v41 )
      goto LABEL_62;
    v11 = (*v41)-- == 1;
    if ( v11 )
      goto LABEL_56;
LABEL_60:
    if ( !v42 )
      goto LABEL_62;
LABEL_61:
    v11 = (*(_DWORD *)v42)-- == 1;
    if ( !v11 )
      goto LABEL_62;
LABEL_78:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
    goto LABEL_62;
  }
  ++*(_DWORD *)v42;
  if ( !v41 )
  {
    v43 = 0;
    v11 = (*(_DWORD *)v42)-- == 1;
    if ( !v11 )
      goto LABEL_62;
    goto LABEL_78;
  }
  v43 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v41, v42);
  v11 = (*v41)-- == 1;
  if ( !v11 )
    goto LABEL_60;
LABEL_56:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v41 + 1) + 48LL))(v41);
  if ( v42 )
    goto LABEL_61;
LABEL_62:
  v44 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v45 = (_DWORD *)v8[6];
  if ( v45 )
    ++*v45;
  v46 = v44(1, 1);
  v47 = v40(0, v43, 1, 0, v46, 0);
  v48 = (_DWORD *)v8[7];
  if ( v48 )
    ++*v48;
  v49 = v39(1, 2, v47);
  v50 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v51 = (_DWORD *)v8[4];
  if ( v51 )
    ++*v51;
  v52 = (_DWORD *)v8[5];
  if ( v52 )
    ++*v52;
  v7 = 1;
  v53 = v50(3, 1);
  v112 = v49;
  v15 = 0;
  v54 = v36(0, v38, 1, 1, v112, v53);
  if ( !v54 )
    goto LABEL_140;
  v55 = v121;
  v121 = (_DWORD *)v54;
  if ( v55 )
  {
    v11 = (*v55)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v55 + 1) + 48LL))();
  }
  v56 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v57 = v8[8];
  if ( v57 )
  {
    ++*(_DWORD *)v57;
    v58 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v57, 1);
    v11 = (*(_DWORD *)v57)-- == 1;
    v113 = v58;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v57 + 8) + 48LL))(v57);
  }
  else
  {
    v113 = 0;
  }
  v59 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v60 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v61 = v8[9];
  if ( v61 )
  {
    ++*(_DWORD *)v61;
    v62 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v61, 1);
    v11 = (*(_DWORD *)v61)-- == 1;
    if ( v11 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
      v63 = v8[10];
      if ( !v63 )
        goto LABEL_83;
      goto LABEL_89;
    }
  }
  else
  {
    v62 = 0;
  }
  v63 = v8[10];
  if ( !v63 )
  {
LABEL_83:
    v64 = 0;
    if ( !v62 )
      goto LABEL_96;
    v11 = (*(_DWORD *)v62)-- == 1;
    if ( !v11 )
    {
LABEL_85:
      if ( !v63 )
        goto LABEL_96;
      goto LABEL_94;
    }
LABEL_91:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
    if ( !v63 )
      goto LABEL_96;
    goto LABEL_94;
  }
LABEL_89:
  ++*(_DWORD *)v63;
  if ( v62 )
  {
    v64 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v62, v63);
    v11 = (*(_DWORD *)v62)-- == 1;
    if ( !v11 )
      goto LABEL_85;
    goto LABEL_91;
  }
  v64 = 0;
LABEL_94:
  v11 = (*(_DWORD *)v63)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
LABEL_96:
  v65 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v66 = (_DWORD *)v8[11];
  if ( v66 )
    ++*v66;
  v7 = 1;
  v67 = v65(1, 1);
  v15 = 0;
  v68 = v60(0, v64, 1, 0, v67, 0);
  v69 = v59(1, 1, v68);
  v70 = v56(0, v113, 1, 0, v69, 0);
  if ( v70 )
  {
    v71 = v122;
    v122 = (_DWORD *)v70;
    if ( v71 )
    {
      v11 = (*v71)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
    }
    v72 = qword_180004F70;
    v73 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, _QWORD, __int64, _QWORD, __int64))(qword_180004F70 + 48);
    v74 = v118;
    if ( v118 )
    {
      ++*v118;
      v72 = qword_180004F70;
    }
    v75 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *))(v72 + 40);
    v76 = (_DWORD *)v8[12];
    if ( v76 )
    {
      ++*v76;
      v72 = qword_180004F70;
    }
    v77 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v72 + 48);
    v78 = v8[13];
    v114 = v73;
    v125 = v75;
    if ( v78 )
    {
      ++*(_DWORD *)v78;
      v79 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v78, 1);
      v11 = (*(_DWORD *)v78)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v78 + 8) + 48LL))(v78);
    }
    else
    {
      v79 = 0;
    }
    v80 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
    v81 = (_DWORD *)v8[5];
    if ( v81 )
      ++*v81;
    if ( v120 )
      ++*v120;
    v82 = v80(1, 2);
    v83 = v77(0, v79, 1, 0, v82, 0);
    v84 = (_DWORD *)v8[14];
    if ( v84 )
      ++*v84;
    v85 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
    v86 = v8[13];
    v124 = v83;
    if ( v86 )
    {
      ++*(_DWORD *)v86;
      v87 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v86, 1);
      v11 = (*(_DWORD *)v86)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v86 + 8) + 48LL))(v86);
    }
    else
    {
      v87 = 0;
    }
    v88 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
    v89 = (_DWORD *)v8[15];
    if ( v89 )
      ++*v89;
    if ( v121 )
      ++*v121;
    v90 = v88(1, 2);
    v91 = v85(0, v87, 1, 0, v90, 0);
    v92 = (_DWORD *)v8[16];
    if ( v92 )
      ++*v92;
    v93 = v122;
    if ( v122 && (++*v122, v94 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 408))(v93), v94 >= 0) )
    {
      if ( !v94 )
      {
        v11 = (*v93)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v93 + 1) + 48LL))(v93);
        v95 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
        v96 = v8[17];
        if ( v96 )
        {
          ++*(_DWORD *)v96;
          v97 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v115, v96, 1);
          v11 = (*(_DWORD *)v96)-- == 1;
          if ( v11 )
          {
            v98 = *(_QWORD *)(v96 + 8);
            v123 = v95;
            v99 = v97;
            (*(void (__fastcall **)(__int64))(v98 + 48))(v96);
            v97 = v99;
            v95 = v123;
            v100 = v8[18];
            if ( !v100 )
              goto LABEL_134;
            goto LABEL_163;
          }
        }
        else
        {
          v97 = 0;
        }
        v100 = v8[18];
        if ( !v100 )
        {
LABEL_134:
          v101 = 0;
          if ( !v97 )
          {
LABEL_170:
            v93 = 0;
            v109 = v95(0, v101, 0, 0, 0, 0);
            if ( v109 )
            {
              v110 = v109;
              v93 = 0;
              if ( (*(int (__fastcall **)(__int64))(qword_180004F70 + 408))(v109) >= 0 )
                v93 = (_DWORD *)v110;
            }
            goto LABEL_139;
          }
          v11 = (*(_DWORD *)v97)-- == 1;
          if ( !v11 )
          {
LABEL_136:
            if ( !v100 )
              goto LABEL_170;
LABEL_168:
            v11 = (*(_DWORD *)v100)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v100 + 8) + 48LL))(v100);
            goto LABEL_170;
          }
LABEL_165:
          (*(void (**)(void))(*(_QWORD *)(v97 + 8) + 48LL))();
          if ( !v100 )
            goto LABEL_170;
          goto LABEL_168;
        }
LABEL_163:
        ++*(_DWORD *)v100;
        if ( !v97 )
        {
          v101 = 0;
          goto LABEL_168;
        }
        v107 = v97;
        v108 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v97, v100);
        v97 = v107;
        v101 = v108;
        v11 = (*(_DWORD *)v97)-- == 1;
        if ( !v11 )
          goto LABEL_136;
        goto LABEL_165;
      }
    }
    else
    {
      v93 = 0;
    }
LABEL_139:
    v102 = v125(3, 3, v76, v124, v84, v91, v92, v93);
    v15 = (_DWORD *)v114(0, v74, 0, 1, 0, v102);
    v7 = 2 - (v15 == 0);
  }
LABEL_140:
  v17 = v118;
  if ( !v118 )
  {
LABEL_141:
    v18 = v119;
    if ( !v119 )
      goto LABEL_144;
    goto LABEL_142;
  }
LABEL_18:
  v11 = (*v17)-- == 1;
  if ( !v11 )
    goto LABEL_141;
  (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
  v18 = v119;
  if ( !v119 )
    goto LABEL_144;
LABEL_142:
  v11 = (*v18)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*((_QWORD *)v18 + 1) + 48LL))();
LABEL_144:
  v103 = v120;
  if ( v120 )
  {
    v11 = (*v120)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v103 + 1) + 48LL))();
  }
  v104 = v121;
  if ( v121 && (v11 = *v121 == 1, --*v121, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v104 + 1) + 48LL))();
    v105 = v122;
    if ( !v122 )
      goto LABEL_151;
  }
  else
  {
    v105 = v122;
    if ( !v122 )
      goto LABEL_151;
  }
  v11 = (*v105)-- == 1;
  if ( v11 )
  {
    (*(void (**)(void))(*((_QWORD *)v105 + 1) + 48LL))();
    if ( v7 == 1 )
      goto LABEL_152;
    goto LABEL_158;
  }
LABEL_151:
  if ( v7 == 1 )
  {
LABEL_152:
    (*(void (__fastcall **)(__int64))(qword_180004F70 + 56))(1);
    return 0;
  }
LABEL_158:
  if ( v15 )
    return v15;
  v15 = *(_DWORD **)(qword_180004F70 + 224);
  if ( v15 )
  {
    ++*v15;
    return v15;
  }
  return 0;
}


// 0x180001c30 CardMasterScoreConfig_max_combo_times

void *__fastcall CardMasterScoreConfig_max_combo_times(void *frame, void *args)
{
  _QWORD *v4; // rbx
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  void *v6; // rsi
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, __int64, __int64, __int64); // r15
  __int64 v8; // rsi
  __int64 v9; // r14
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64, __int64); // r13
  _DWORD *v12; // rsi
  __int64 v13; // rdi
  __int64 v14; // r12
  __int64 v15; // rsi
  __int64 (__fastcall *v16)(__int64, __int64); // rax
  _DWORD *v17; // r8
  _DWORD *v18; // r9
  __int64 v19; // rax
  __int64 v20; // rax
  _DWORD *v21; // rcx
  char v23[8]; // [rsp+30h] [rbp-68h] BYREF
  __int64 v24; // [rsp+38h] [rbp-60h]
  _QWORD *v25; // [rsp+48h] [rbp-50h]
  _DWORD *v26; // [rsp+50h] [rbp-48h] BYREF

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180004F70 + 8))(v23, 0, 40);
  v24 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v25 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v23, args, 1, &v26) )
    return 0;
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180004F70 + 48);
  v8 = v4[3];
  if ( v8 )
  {
    ++*(_DWORD *)v8;
    v9 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v23, v8, 1);
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
  }
  else
  {
    v9 = 0;
  }
  v11 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v12 = v26;
  if ( v26 )
    ++*v26;
  v13 = v4[4];
  if ( v13 )
  {
    ++*(_DWORD *)v13;
    if ( v12 )
    {
      v14 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v12, v13);
      v10 = (*v12)-- == 1;
      if ( v10 )
        goto LABEL_17;
      goto LABEL_18;
    }
    v14 = 0;
    v10 = (*(_DWORD *)v13)-- == 1;
    if ( v10 )
LABEL_29:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
  }
  else
  {
    v14 = 0;
    if ( v12 )
    {
      v10 = (*v12)-- == 1;
      if ( v10 )
LABEL_17:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v12 + 1) + 48LL))(v12);
LABEL_18:
      if ( !v13 )
        goto LABEL_20;
      v10 = (*(_DWORD *)v13)-- == 1;
      if ( !v10 )
        goto LABEL_20;
      goto LABEL_29;
    }
  }
LABEL_20:
  v15 = v11(1, 1, v14);
  v16 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v17 = (_DWORD *)v4[5];
  if ( v17 )
    ++*v17;
  v18 = (_DWORD *)v4[6];
  if ( v18 )
    ++*v18;
  v19 = v16(3, 1);
  v20 = v7(0, v9, 1, 1, v15, v19);
  v6 = (void *)v20;
  v21 = v26;
  if ( v26 && (v10 = *v26 == 1, --*v26, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v21 + 1) + 48LL))();
    if ( v6 )
      return v6;
  }
  else if ( v20 )
  {
    return v6;
  }
  (*(void (__fastcall **)(__int64))(qword_180004F70 + 56))(1);
  return 0;
}


// 0x180001e30 CardMasterScoreState_reset

void *__fastcall CardMasterScoreState_reset(void *frame, void *args)
{
  _QWORD *v4; // rbp
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  void *result; // rax
  _DWORD *v7; // rbx
  __int64 v8; // rdi
  __int64 v9; // rsi
  int v10; // r14d
  bool v11; // zf
  int v12; // esi
  _DWORD *v13; // rcx
  __int64 v14; // rax
  _DWORD *v15; // rbx
  __int64 v16; // rdi
  __int64 v17; // rsi
  int v18; // ebp
  _BYTE v19[8]; // [rsp+20h] [rbp-58h] BYREF
  __int64 v20; // [rsp+28h] [rbp-50h]
  _QWORD *v21; // [rsp+38h] [rbp-40h]
  _DWORD *v22; // [rsp+40h] [rbp-38h] BYREF

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180004F70 + 8))(v19, 0, 40);
  v20 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v21 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v19, args, 1, &v22) )
    return 0;
  v7 = v22;
  if ( v22 )
    ++*v22;
  v8 = v4[4];
  if ( v8 )
    ++*(_DWORD *)v8;
  v9 = v4[3];
  if ( v9 && (++*(_DWORD *)v9, v7) && v8 )
  {
    v10 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180004F70 + 416))(v7, v8, v9);
    v11 = (*v7)-- == 1;
    if ( v11 )
LABEL_16:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  }
  else
  {
    v10 = -1;
    if ( v7 )
    {
      v11 = (*v7)-- == 1;
      if ( v11 )
        goto LABEL_16;
    }
  }
  if ( v8 && (v11 = *(_DWORD *)v8 == 1, --*(_DWORD *)v8, v11) )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    if ( !v9 )
    {
LABEL_21:
      v12 = 0;
      if ( v10 )
        goto LABEL_22;
      goto LABEL_29;
    }
  }
  else if ( !v9 )
  {
    goto LABEL_21;
  }
  v11 = (*(_DWORD *)v9)-- == 1;
  if ( !v11 )
    goto LABEL_21;
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
  v12 = 0;
  if ( v10 )
  {
LABEL_22:
    v13 = v22;
    if ( !v22 )
      goto LABEL_48;
    goto LABEL_23;
  }
LABEL_29:
  v15 = v22;
  if ( v22 )
    ++*v22;
  v16 = v4[5];
  if ( v16 )
    ++*(_DWORD *)v16;
  v17 = v4[3];
  if ( v17 && (++*(_DWORD *)v17, v15) && v16 )
  {
    v18 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180004F70 + 416))(v15, v16, v17);
    v11 = (*v15)-- == 1;
    if ( v11 )
LABEL_40:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v15 + 1) + 48LL))(v15);
  }
  else
  {
    v18 = -1;
    if ( v15 )
    {
      v11 = (*v15)-- == 1;
      if ( v11 )
        goto LABEL_40;
    }
  }
  if ( v16 )
  {
    v11 = (*(_DWORD *)v16)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
  }
  if ( v17 )
  {
    v11 = (*(_DWORD *)v17)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
  }
  v12 = -(v18 == 0);
  v13 = v22;
  if ( !v22 )
  {
LABEL_48:
    v14 = qword_180004F70;
    if ( !v12 )
      goto LABEL_25;
    goto LABEL_49;
  }
LABEL_23:
  v11 = (*v13)-- == 1;
  if ( !v11 )
    goto LABEL_48;
  (*(void (**)(void))(*((_QWORD *)v13 + 1) + 48LL))();
  v14 = qword_180004F70;
  if ( !v12 )
  {
LABEL_25:
    (*(void (__fastcall **)(__int64))(v14 + 56))(1);
    return 0;
  }
LABEL_49:
  if ( (*(__int64 (**)(void))(v14 + 296))() )
    (*(void (**)(void))(qword_180004F70 + 288))();
  result = *(void **)(qword_180004F70 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}


// 0x180002080 CardMasterScoreCalculator___init__

void *__fastcall CardMasterScoreCalculator___init__(void *frame, void *args)
{
  __int64 v4; // rbp
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rdi
  __int64 v7; // rsi
  _DWORD *v8; // rbx
  int v9; // eax
  bool v10; // zf
  __int64 (__fastcall *v11)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  __int64 v12; // rbx
  __int64 v13; // rbp
  int v14; // ebp
  _DWORD *v15; // rcx
  _DWORD *v16; // rcx
  __int64 v17; // rax
  void *result; // rax
  __int64 v19; // rax
  __int64 v20; // rbp
  _BYTE v21[8]; // [rsp+30h] [rbp-58h] BYREF
  __int64 v22; // [rsp+38h] [rbp-50h]
  __int64 v23; // [rsp+48h] [rbp-40h]
  _DWORD *v24; // [rsp+50h] [rbp-38h] BYREF
  _DWORD *v25; // [rsp+58h] [rbp-30h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180004F70 + 8))(v21, 0, 48);
  v22 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v23 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v21, args, 2, &v24) )
    return 0;
  v6 = v24;
  if ( v24 )
    ++*v24;
  v7 = *(_QWORD *)(v4 + 32);
  if ( v7 )
    ++*(_DWORD *)v7;
  v8 = v25;
  if ( !v25 || (++*v25, v9 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 408))(v8), v9 < 0) )
  {
    v8 = 0;
    goto LABEL_17;
  }
  if ( !v9 )
  {
    v10 = (*v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
    v11 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
    v12 = *(_QWORD *)(v4 + 24);
    if ( v12 )
    {
      ++*(_DWORD *)v12;
      v13 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v21, v12, 1);
      v10 = (*(_DWORD *)v12)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
    }
    else
    {
      v13 = 0;
    }
    v8 = 0;
    v19 = v11(0, v13, 0, 0, 0, 0);
    if ( !v19 )
      goto LABEL_17;
    v20 = v19;
    v8 = 0;
    if ( (*(int (__fastcall **)(__int64))(qword_180004F70 + 408))(v19) >= 0 )
      v8 = (_DWORD *)v20;
  }
  if ( v6 && v7 && v8 )
  {
    v14 = (*(__int64 (__fastcall **)(_DWORD *, __int64, _DWORD *))(qword_180004F70 + 416))(v6, v7, v8);
    v10 = (*v6)-- == 1;
    if ( !v10 )
      goto LABEL_20;
    goto LABEL_19;
  }
LABEL_17:
  v14 = -1;
  if ( v6 )
  {
    v10 = (*v6)-- == 1;
    if ( v10 )
LABEL_19:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v6 + 1) + 48LL))(v6);
  }
LABEL_20:
  if ( v7 )
  {
    v10 = (*(_DWORD *)v7)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v7 + 8) + 48LL))(v7);
  }
  if ( v8 )
  {
    v10 = (*v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
  }
  v15 = v24;
  if ( v24 && (v10 = *v24 == 1, --*v24, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
    v16 = v25;
    if ( !v25 )
      goto LABEL_30;
  }
  else
  {
    v16 = v25;
    if ( !v25 )
      goto LABEL_30;
  }
  v10 = (*v16)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v16 + 1) + 48LL))();
    v17 = qword_180004F70;
    if ( v14 )
      goto LABEL_31;
    goto LABEL_36;
  }
LABEL_30:
  v17 = qword_180004F70;
  if ( v14 )
  {
LABEL_31:
    (*(void (__fastcall **)(__int64))(v17 + 56))(1);
    return 0;
  }
LABEL_36:
  if ( (*(__int64 (**)(void))(v17 + 296))() )
    (*(void (**)(void))(qword_180004F70 + 288))();
  result = *(void **)(qword_180004F70 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}


// 0x1800022f0 CardMasterScoreCalculator_calculate_burn_batch

void *__fastcall CardMasterScoreCalculator_calculate_burn_batch(void *frame, void *args)
{
  _QWORD *v4; // rdi
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  _QWORD *v6; // rbp
  __int64 v7; // rax
  __int64 v8; // rbx
  _DWORD *v9; // rdi
  bool v10; // zf
  __int64 v11; // rax
  _DWORD *v12; // rcx
  __int64 (__fastcall *v13)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v14; // rdi
  __int64 v15; // rbx
  __int64 v16; // rax
  __int64 (__fastcall *v17)(__int64, __int64, _DWORD *, __int64); // r14
  _DWORD *v18; // rdi
  __int64 (__fastcall *v19)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _QWORD *v20; // r13
  __int64 v21; // rsi
  __int64 v22; // rbp
  __int64 (__fastcall *v23)(__int64, __int64); // rax
  __int64 v24; // rax
  __int64 v25; // rax
  __int64 v26; // rax
  __int64 v27; // rax
  __int64 v28; // rsi
  int v29; // edi
  _QWORD *v30; // r12
  __int64 v31; // rcx
  _DWORD *v32; // rcx
  _QWORD *v33; // r12
  _DWORD *v34; // rcx
  __int64 (__fastcall *v35)(__int64, __int64, __int64); // r14
  __int64 (__fastcall *v36)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v37; // rdi
  __int64 v38; // rsi
  __int64 (__fastcall *v39)(__int64, __int64); // rax
  __int64 v40; // rax
  __int64 v41; // rsi
  _DWORD *v42; // rbp
  __int64 v43; // rbx
  __int64 v44; // rdi
  __int64 v45; // rbx
  __int64 v46; // rbp
  __int64 v47; // rax
  _DWORD *v48; // rcx
  __int64 (__fastcall *v49)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v50; // rsi
  __int64 v51; // rdi
  int v52; // ebp
  _DWORD *v53; // rsi
  _DWORD *v54; // rcx
  _DWORD *v55; // rcx
  _DWORD *v56; // rcx
  _DWORD *v57; // rcx
  _DWORD *v58; // rcx
  _DWORD *v59; // rcx
  _DWORD *v60; // rcx
  _DWORD *v61; // rcx
  _DWORD *v62; // rcx
  _DWORD *v63; // rcx
  __int64 (__fastcall *v65)(__int64, __int64); // rax
  __int64 v66; // rax
  __int64 v67; // rax
  _DWORD *v68; // rcx
  _DWORD *v69; // rax
  _DWORD *v70; // rcx
  _DWORD *v71; // rax
  _DWORD *v72; // rcx
  __int64 (__fastcall *v73)(char *, __int64); // rax
  _DWORD *v74; // r9
  __int64 v75; // rax
  __int64 v76; // rsi
  int v77; // edi
  __int64 v78; // rax
  __int64 (__fastcall *v79)(_DWORD *, __int64, __int64); // r14
  _DWORD *v80; // rdi
  __int64 (__fastcall *v81)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v82; // rsi
  __int64 v83; // rbx
  _DWORD *v84; // rbx
  __int64 v85; // rdi
  __int64 (__fastcall *v86)(__int64, __int64); // rax
  _DWORD *v87; // r8
  __int64 v88; // rax
  __int64 v89; // rax
  __int64 v90; // rax
  _DWORD *v91; // rcx
  __int64 v92; // rdi
  __int64 *v93; // rbx
  __int64 (__fastcall *v94)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v95; // rdx
  __int64 v96; // rax
  __int64 v97; // rsi
  _DWORD *v98; // rdi
  __int64 v99; // rbx
  int v100; // r14d
  __int64 (__fastcall *v101)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *); // r13
  _DWORD *v102; // r12
  _DWORD *v103; // r14
  _DWORD *v104; // r15
  __int64 (__fastcall *v105)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v106; // rsi
  __int64 v107; // rbp
  __int64 (__fastcall *v108)(__int64, __int64); // rax
  _DWORD *v109; // r8
  __int64 v110; // rax
  __int64 v111; // rax
  _DWORD *v112; // rcx
  _DWORD *v113; // rdx
  _DWORD *v114; // rbp
  _DWORD *v115; // rdi
  _DWORD *v116; // rsi
  _DWORD *v117; // rbx
  __int64 v118; // rax
  __int64 (__fastcall *v119)(__int64, __int64, __int64); // r15
  _DWORD *v120; // rbx
  __int64 v121; // rdi
  __int64 v122; // r14
  _DWORD *v123; // rsi
  __int64 v124; // rbx
  __int64 v125; // rdi
  __int64 v126; // rbx
  __int64 v127; // rsi
  _DWORD *v128; // rax
  _DWORD *v129; // rcx
  __int64 (__fastcall *v130)(char *, __int64, _DWORD *); // rbx
  _DWORD *v131; // r9
  __int64 v132; // rax
  __int64 v133; // rsi
  int v134; // edi
  _DWORD *v135; // rbx
  _QWORD *v136; // r15
  __int64 v137; // rsi
  __int64 v138; // rdi
  __int64 v139; // rbx
  _DWORD *v140; // rcx
  __int64 (__fastcall *v141)(char *, __int64); // rax
  __int64 v142; // rax
  __int64 v143; // rsi
  int v144; // edi
  _DWORD *v145; // rax
  _DWORD *v146; // rcx
  __int64 (__fastcall *v147)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v148; // rbx
  __int64 v149; // rdi
  __int64 v150; // rsi
  __int64 (__fastcall *v151)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v152; // rbx
  __int64 v153; // rdi
  __int64 v154; // rsi
  __int64 v155; // rbx
  __int64 v156; // rdi
  __int64 (__fastcall *v157)(__int64, __int64); // rax
  __int64 v158; // rax
  __int64 v159; // r14
  __int64 (__fastcall *v160)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v161; // rdi
  __int64 v162; // rbx
  __int64 v163; // rsi
  __int64 v164; // rdi
  __int64 v165; // r12
  __int64 (__fastcall *v166)(__int64, __int64, __int64); // rbx
  _DWORD *v167; // rbp
  __int64 v168; // rsi
  __int64 v169; // rdi
  __int64 v170; // rax
  __int64 v171; // rax
  __int64 v172; // rax
  __int64 v173; // rbx
  __int64 v174; // rdi
  __int64 (__fastcall *v175)(__int64, __int64); // rax
  __int64 v176; // rax
  _DWORD *v177; // rcx
  _DWORD *v178; // rbx
  __int64 v179; // rdi
  _DWORD *v180; // rsi
  int v181; // ebp
  _QWORD *v182; // [rsp+60h] [rbp-D8h]
  __int64 v183; // [rsp+60h] [rbp-D8h]
  __int64 v184; // [rsp+68h] [rbp-D0h]
  __int64 (__fastcall *v185)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // [rsp+68h] [rbp-D0h]
  __int64 (__fastcall *v186)(__int64, __int64, __int64); // [rsp+68h] [rbp-D0h]
  char v187[8]; // [rsp+70h] [rbp-C8h] BYREF
  __int64 v188; // [rsp+78h] [rbp-C0h]
  _QWORD *v189; // [rsp+88h] [rbp-B0h]
  _DWORD *v190; // [rsp+90h] [rbp-A8h] BYREF
  _DWORD *v191; // [rsp+98h] [rbp-A0h]
  _DWORD *v192; // [rsp+A0h] [rbp-98h]
  _DWORD *v193; // [rsp+A8h] [rbp-90h]
  _DWORD *v194; // [rsp+B0h] [rbp-88h]
  _DWORD *v195; // [rsp+B8h] [rbp-80h]
  _DWORD *v196; // [rsp+C0h] [rbp-78h]
  _DWORD *v197; // [rsp+C8h] [rbp-70h]
  _DWORD *v198; // [rsp+D0h] [rbp-68h]
  _DWORD *v199; // [rsp+D8h] [rbp-60h]
  __int64 v200; // [rsp+E0h] [rbp-58h] BYREF
  __int64 v201; // [rsp+E8h] [rbp-50h]
  _DWORD *v202; // [rsp+F0h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_180004F70 + 8))(v187, 0, 112);
  v188 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v189 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v187, args, 3, &v190) )
    return 0;
  v182 = v4;
  v6 = v189;
  (*(void (__fastcall **)(__int64 *, _QWORD, __int64))(qword_180004F70 + 8))(&v200, 0, 24);
  v200 = 0;
  v7 = (*(__int64 (__fastcall **)(_QWORD))(qword_180004F70 + 344))(0);
  if ( !v7 )
    goto LABEL_84;
  v8 = v7;
  v9 = v191;
  if ( !v191 )
    goto LABEL_35;
  ++*v191;
  v201 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 400))(v9);
  v10 = (*v9)-- == 1;
  if ( !v10 )
  {
    if ( v201 )
      goto LABEL_8;
LABEL_35:
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v8 = 0;
    goto LABEL_38;
  }
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9);
  if ( !v201 )
    goto LABEL_35;
LABEL_8:
  v11 = (*(__int64 (**)(void))(qword_180004F70 + 112))();
  if ( v11 )
  {
    v184 = v8;
    do
    {
      v12 = v202;
      v202 = (_DWORD *)v11;
      if ( v12 )
      {
        v10 = (*v12)-- == 1;
        if ( v10 )
          (*(void (**)(void))(*((_QWORD *)v12 + 1) + 48LL))();
      }
      v13 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
      v14 = v6[3];
      if ( v14 )
      {
        ++*(_DWORD *)v14;
        v15 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v14, 1);
        v10 = (*(_DWORD *)v14)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
      }
      else
      {
        v15 = 0;
      }
      v16 = qword_180004F70;
      v17 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_180004F70 + 40);
      v18 = (_DWORD *)v6[4];
      if ( v18 )
      {
        ++*v18;
        v16 = qword_180004F70;
      }
      v19 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v16 + 48);
      v20 = v6;
      v21 = v6[5];
      if ( v21 )
      {
        ++*(_DWORD *)v21;
        v22 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v21, 1);
        v10 = (*(_DWORD *)v21)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
      }
      else
      {
        v22 = 0;
      }
      v23 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
      if ( v202 )
        ++*v202;
      v24 = v23(1, 1);
      v25 = v19(0, v22, 1, 0, v24, 0);
      v26 = v17(1, 2, v18, v25);
      v27 = v13(0, v15, 1, 0, v26, 0);
      v8 = v184;
      if ( !v27 )
        goto LABEL_84;
      v28 = v27;
      v6 = v20;
      v29 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 336))(v184, v27);
      v10 = (*(_DWORD *)v28)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
      if ( v29 == -1 )
        goto LABEL_35;
      v11 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 112))(v201);
    }
    while ( v11 );
  }
  if ( !(*(__int64 (**)(void))(qword_180004F70 + 296))() )
  {
LABEL_38:
    v30 = v182;
    v31 = v201;
    if ( !v201 )
      goto LABEL_41;
    goto LABEL_39;
  }
  v10 = (*(_DWORD *)v8)-- == 1;
  v30 = v182;
  if ( v10 )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v8 = 0;
    v31 = v201;
    if ( !v201 )
      goto LABEL_41;
  }
  else
  {
    v8 = 0;
    v31 = v201;
    if ( !v201 )
      goto LABEL_41;
  }
LABEL_39:
  v10 = (*(_DWORD *)v31)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*(_QWORD *)(v31 + 8) + 48LL))();
LABEL_41:
  v32 = v202;
  if ( v202 && (v10 = *v202 == 1, --*v202, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
    if ( !v8 )
      goto LABEL_84;
  }
  else if ( !v8 )
  {
LABEL_84:
    v52 = 1;
    v53 = 0;
    goto LABEL_85;
  }
  v33 = v30 + 3;
  v34 = v193;
  v193 = (_DWORD *)v8;
  if ( v34 )
  {
    v10 = (*v34)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
  }
  v35 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 32);
  v36 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v37 = v33[3];
  if ( v37 )
  {
    ++*(_DWORD *)v37;
    v38 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v37, 1);
    v10 = (*(_DWORD *)v37)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
  }
  else
  {
    v38 = 0;
  }
  v39 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  if ( v193 )
    ++*v193;
  v40 = v39(1, 1);
  v41 = v36(0, v38, 1, 0, v40, 0);
  v42 = v190;
  if ( v190 )
    ++*v190;
  v43 = v33[4];
  if ( !v43 )
  {
    v44 = 0;
    if ( !v42 )
      goto LABEL_66;
    v10 = (*v42)-- == 1;
    if ( v10 )
    {
LABEL_60:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v42 + 1) + 48LL))(v42);
      if ( !v43 )
      {
LABEL_66:
        v45 = v33[5];
        if ( v45 )
          goto LABEL_67;
LABEL_73:
        v46 = 0;
        if ( !v44 )
          goto LABEL_77;
        v10 = (*(_DWORD *)v44)-- == 1;
        if ( v10 )
          goto LABEL_69;
LABEL_75:
        if ( !v45 )
          goto LABEL_77;
LABEL_76:
        v10 = (*(_DWORD *)v45)-- == 1;
        if ( !v10 )
          goto LABEL_77;
LABEL_124:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
        goto LABEL_77;
      }
      goto LABEL_65;
    }
LABEL_64:
    if ( !v43 )
      goto LABEL_66;
LABEL_65:
    v10 = (*(_DWORD *)v43)-- == 1;
    if ( !v10 )
      goto LABEL_66;
    goto LABEL_72;
  }
  ++*(_DWORD *)v43;
  if ( v42 )
  {
    v44 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v42, v43);
    v10 = (*v42)-- == 1;
    if ( v10 )
      goto LABEL_60;
    goto LABEL_64;
  }
  v44 = 0;
  v10 = (*(_DWORD *)v43)-- == 1;
  if ( !v10 )
    goto LABEL_66;
LABEL_72:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v43 + 8) + 48LL))(v43);
  v45 = v33[5];
  if ( !v45 )
    goto LABEL_73;
LABEL_67:
  ++*(_DWORD *)v45;
  if ( !v44 )
  {
    v46 = 0;
    v10 = (*(_DWORD *)v45)-- == 1;
    if ( !v10 )
      goto LABEL_77;
    goto LABEL_124;
  }
  v46 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v44, v45);
  v10 = (*(_DWORD *)v44)-- == 1;
  if ( !v10 )
    goto LABEL_75;
LABEL_69:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44);
  if ( v45 )
    goto LABEL_76;
LABEL_77:
  v47 = v35(v41, v46, 29);
  if ( !v47 )
    goto LABEL_84;
  v48 = v194;
  v194 = (_DWORD *)v47;
  if ( v48 )
  {
    v10 = (*v48)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
  }
  v49 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v50 = v33[6];
  if ( v50 )
  {
    ++*(_DWORD *)v50;
    v51 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v50, 1);
    v10 = (*(_DWORD *)v50)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v50 + 8) + 48LL))(v50);
  }
  else
  {
    v51 = 0;
  }
  v65 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  if ( v193 )
    ++*v193;
  v52 = 1;
  v66 = v65(1, 1);
  v53 = 0;
  v67 = v49(0, v51, 1, 0, v66, 0);
  if ( !v67 )
    goto LABEL_85;
  v68 = v195;
  v195 = (_DWORD *)v67;
  if ( v68 )
  {
    v10 = (*v68)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v68 + 1) + 48LL))();
  }
  v69 = (_DWORD *)v33[1];
  if ( !v69 )
    goto LABEL_338;
  ++*v69;
  v70 = v196;
  v196 = v69;
  if ( v70 )
  {
    v10 = (*v70)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v70 + 1) + 48LL))();
  }
  v71 = (_DWORD *)v33[1];
  if ( !v71 )
    goto LABEL_338;
  ++*v71;
  v72 = v197;
  v197 = v71;
  if ( v72 )
  {
    v10 = (*v72)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v72 + 1) + 48LL))();
  }
  v73 = *(__int64 (__fastcall **)(char *, __int64))(qword_180004F70 + 64);
  if ( v195 )
    ++*v195;
  v74 = (_DWORD *)v33[1];
  if ( v74 )
    ++*v74;
  v75 = v73(v187, 4);
  if ( !v75 )
    goto LABEL_338;
  v76 = v75;
  v77 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v75);
  v10 = (*(_DWORD *)v76)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v76 + 8) + 48LL))(v76);
  if ( v77 == -1 )
  {
LABEL_338:
    v53 = 0;
    v54 = v190;
    if ( !v190 )
      goto LABEL_88;
    goto LABEL_86;
  }
  if ( !v77 )
    goto LABEL_149;
  v84 = v192;
  if ( v192 )
    ++*v192;
  v85 = v33[7];
  if ( !v85 )
  {
    v53 = 0;
    if ( !v84 )
      goto LABEL_85;
    v10 = (*v84)-- == 1;
    if ( v10 )
    {
LABEL_161:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v84 + 1) + 48LL))(v84);
      if ( !v85 )
        goto LABEL_183;
      goto LABEL_181;
    }
    goto LABEL_177;
  }
  ++*(_DWORD *)v85;
  if ( v84 )
  {
    v53 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v84, v85);
    v10 = (*v84)-- == 1;
    if ( v10 )
      goto LABEL_161;
LABEL_177:
    if ( !v85 )
      goto LABEL_183;
    goto LABEL_181;
  }
  v53 = 0;
LABEL_181:
  v10 = (*(_DWORD *)v85)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v85 + 8) + 48LL))(v85);
LABEL_183:
  if ( !v53 )
    goto LABEL_338;
  v94 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180004F70 + 32);
  v95 = v195;
  if ( v195 )
    ++*v195;
  v96 = v94(v53, v95, 14);
  if ( !v96 )
    goto LABEL_338;
  v97 = v96;
  v98 = v192;
  if ( v192 )
    ++*v192;
  v99 = v33[7];
  if ( !v99 )
  {
    v100 = -1;
    if ( !v98 )
      goto LABEL_230;
    v10 = (*v98)-- == 1;
    if ( v10 )
    {
LABEL_192:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v98 + 1) + 48LL))(v98);
      if ( !v99 )
        goto LABEL_230;
      goto LABEL_228;
    }
LABEL_225:
    if ( !v99 )
      goto LABEL_230;
    goto LABEL_228;
  }
  ++*(_DWORD *)v99;
  if ( v98 )
  {
    v100 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180004F70 + 416))(v98, v99, v96);
    v10 = (*v98)-- == 1;
    if ( v10 )
      goto LABEL_192;
    goto LABEL_225;
  }
  v100 = -1;
LABEL_228:
  v10 = (*(_DWORD *)v99)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v99 + 8) + 48LL))(v99);
LABEL_230:
  v10 = (*(_DWORD *)v97)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
  if ( v100 == -1 )
    goto LABEL_338;
  v119 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 32);
  v120 = v192;
  if ( v192 )
    ++*v192;
  v121 = v33[7];
  if ( !v121 )
  {
    v122 = 0;
    if ( !v120 )
      goto LABEL_247;
    v10 = (*v120)-- == 1;
    if ( v10 )
    {
LABEL_238:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v120 + 1) + 48LL))(v120);
      if ( !v121 )
        goto LABEL_247;
      goto LABEL_245;
    }
LABEL_242:
    if ( !v121 )
      goto LABEL_247;
    goto LABEL_245;
  }
  ++*(_DWORD *)v121;
  if ( v120 )
  {
    v122 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v120, v121);
    v10 = (*v120)-- == 1;
    if ( v10 )
      goto LABEL_238;
    goto LABEL_242;
  }
  v122 = 0;
LABEL_245:
  v10 = (*(_DWORD *)v121)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v121 + 8) + 48LL))(v121);
LABEL_247:
  v123 = v190;
  if ( v190 )
    ++*v190;
  v124 = v33[4];
  if ( !v124 )
  {
    v125 = 0;
    if ( !v123 )
      goto LABEL_261;
    v10 = (*v123)-- == 1;
    if ( v10 )
    {
LABEL_252:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v123 + 1) + 48LL))(v123);
      if ( !v124 )
        goto LABEL_261;
      goto LABEL_259;
    }
LABEL_256:
    if ( !v124 )
      goto LABEL_261;
    goto LABEL_259;
  }
  ++*(_DWORD *)v124;
  if ( v123 )
  {
    v125 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v123, v124);
    v10 = (*v123)-- == 1;
    if ( v10 )
      goto LABEL_252;
    goto LABEL_256;
  }
  v125 = 0;
LABEL_259:
  v10 = (*(_DWORD *)v124)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v124 + 8) + 48LL))(v124);
LABEL_261:
  v126 = v33[8];
  if ( !v126 )
  {
    v127 = 0;
    if ( !v125 )
      goto LABEL_273;
    v10 = (*(_DWORD *)v125)-- == 1;
    if ( v10 )
    {
LABEL_264:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v125 + 8) + 48LL))(v125);
      if ( !v126 )
        goto LABEL_273;
      goto LABEL_271;
    }
LABEL_268:
    if ( !v126 )
      goto LABEL_273;
    goto LABEL_271;
  }
  ++*(_DWORD *)v126;
  if ( v125 )
  {
    v127 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v125, v126);
    v10 = (*(_DWORD *)v125)-- == 1;
    if ( v10 )
      goto LABEL_264;
    goto LABEL_268;
  }
  v127 = 0;
LABEL_271:
  v10 = (*(_DWORD *)v126)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v126 + 8) + 48LL))(v126);
LABEL_273:
  v128 = (_DWORD *)v119(v122, v127, 36);
  if ( !v128 )
    goto LABEL_338;
  v129 = v197;
  v197 = v128;
  if ( v129 )
  {
    v10 = (*v129)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v129 + 1) + 48LL))();
    v128 = v197;
    v130 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180004F70 + 64);
    if ( !v197 )
    {
      v128 = 0;
      v131 = (_DWORD *)v33[1];
      if ( !v131 )
        goto LABEL_283;
      goto LABEL_282;
    }
  }
  else
  {
    v130 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_180004F70 + 64);
  }
  ++*v128;
  v131 = (_DWORD *)v33[1];
  if ( v131 )
LABEL_282:
    ++*v131;
LABEL_283:
  v132 = v130(v187, 4, v128);
  if ( !v132 )
    goto LABEL_338;
  v133 = v132;
  v134 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v132);
  v10 = (*(_DWORD *)v133)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v133 + 8) + 48LL))(v133);
  if ( v134 == -1 )
    goto LABEL_338;
  if ( !v134 )
    goto LABEL_149;
  v135 = v190;
  if ( v190 )
    ++*v190;
  v136 = v33;
  v137 = v33[4];
  if ( !v137 )
  {
    v138 = 0;
    if ( !v135 )
      goto LABEL_302;
    v10 = (*v135)-- == 1;
    if ( v10 )
    {
LABEL_293:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v135 + 1) + 48LL))(v135);
      if ( !v137 )
        goto LABEL_302;
      goto LABEL_300;
    }
LABEL_297:
    if ( !v137 )
      goto LABEL_302;
    goto LABEL_300;
  }
  ++*(_DWORD *)v137;
  if ( v135 )
  {
    v138 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v135, v137);
    v10 = (*v135)-- == 1;
    if ( v10 )
      goto LABEL_293;
    goto LABEL_297;
  }
  v138 = 0;
LABEL_300:
  v10 = (*(_DWORD *)v137)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v137 + 8) + 48LL))(v137);
LABEL_302:
  v139 = v33[9];
  if ( !v139 )
  {
    v53 = 0;
    if ( !v138 )
      goto LABEL_85;
    v10 = (*(_DWORD *)v138)-- == 1;
    if ( v10 )
    {
LABEL_305:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v138 + 8) + 48LL))(v138);
      if ( !v139 )
        goto LABEL_314;
      goto LABEL_312;
    }
LABEL_309:
    if ( !v139 )
      goto LABEL_314;
    goto LABEL_312;
  }
  ++*(_DWORD *)v139;
  if ( v138 )
  {
    v53 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v138, v139);
    v10 = (*(_DWORD *)v138)-- == 1;
    if ( v10 )
      goto LABEL_305;
    goto LABEL_309;
  }
  v53 = 0;
LABEL_312:
  v10 = (*(_DWORD *)v139)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v139 + 8) + 48LL))(v139);
LABEL_314:
  if ( !v53 )
    goto LABEL_338;
  v140 = v198;
  v198 = v53;
  if ( v140 )
  {
    v10 = (*v140)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v140 + 1) + 48LL))();
  }
  v141 = *(__int64 (__fastcall **)(char *, __int64))(qword_180004F70 + 64);
  if ( v197 )
    ++*v197;
  if ( v198 )
    ++*v198;
  v142 = v141(v187, 1);
  if ( !v142 )
    goto LABEL_454;
  v143 = v142;
  v144 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v142);
  v10 = (*(_DWORD *)v143)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v143 + 8) + 48LL))(v143);
  if ( v144 == -1 )
  {
LABEL_454:
    v53 = 0;
    v52 = 1;
    v54 = v190;
    if ( !v190 )
      goto LABEL_88;
    goto LABEL_86;
  }
  if ( !v144 )
  {
    v145 = v198;
    if ( !v198 )
      goto LABEL_454;
    ++*v198;
    v146 = v197;
    v197 = v145;
    if ( v146 )
    {
      v10 = (*v146)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v146 + 1) + 48LL))();
    }
    v147 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
    v148 = v190;
    if ( v190 )
      ++*v190;
    v149 = v33[4];
    if ( v149 )
    {
      ++*(_DWORD *)v149;
      if ( !v148 )
      {
        v150 = 0;
LABEL_415:
        v10 = (*(_DWORD *)v149)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v149 + 8) + 48LL))(v149);
LABEL_417:
        v173 = v33[10];
        if ( v173 )
        {
          ++*(_DWORD *)v173;
          if ( !v150 )
          {
            v174 = 0;
LABEL_427:
            v10 = (*(_DWORD *)v173)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v173 + 8) + 48LL))(v173);
LABEL_429:
            v175 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
            if ( v197 )
              ++*v197;
            v52 = 1;
            v176 = v175(1, 1);
            v53 = 0;
            v172 = v147(0, v174, 1, 0, v176, 0);
            if ( v172 )
              goto LABEL_432;
LABEL_85:
            v54 = v190;
            if ( !v190 )
              goto LABEL_88;
            goto LABEL_86;
          }
          v174 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v150, v173);
          v10 = (*(_DWORD *)v150)-- == 1;
          if ( v10 )
          {
LABEL_420:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v150 + 8) + 48LL))(v150);
            if ( !v173 )
              goto LABEL_429;
            goto LABEL_427;
          }
        }
        else
        {
          v174 = 0;
          if ( !v150 )
            goto LABEL_429;
          v10 = (*(_DWORD *)v150)-- == 1;
          if ( v10 )
            goto LABEL_420;
        }
        if ( !v173 )
          goto LABEL_429;
        goto LABEL_427;
      }
      v150 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v148, v149);
      v10 = (*v148)-- == 1;
      if ( v10 )
      {
LABEL_336:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v148 + 1) + 48LL))(v148);
        if ( !v149 )
          goto LABEL_417;
        goto LABEL_415;
      }
    }
    else
    {
      v150 = 0;
      if ( !v148 )
        goto LABEL_417;
      v10 = (*v148)-- == 1;
      if ( v10 )
        goto LABEL_336;
    }
    if ( !v149 )
      goto LABEL_417;
    goto LABEL_415;
  }
  v186 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 32);
  v151 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v152 = v190;
  if ( v190 )
    ++*v190;
  v153 = v33[4];
  if ( !v153 )
  {
    v154 = 0;
    if ( !v152 )
      goto LABEL_358;
    v10 = (*v152)-- == 1;
    if ( v10 )
    {
LABEL_345:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v152 + 1) + 48LL))(v152);
      if ( !v153 )
        goto LABEL_358;
      goto LABEL_356;
    }
LABEL_349:
    if ( !v153 )
      goto LABEL_358;
    goto LABEL_356;
  }
  ++*(_DWORD *)v153;
  if ( v152 )
  {
    v154 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v152, v153);
    v10 = (*v152)-- == 1;
    if ( v10 )
      goto LABEL_345;
    goto LABEL_349;
  }
  v154 = 0;
LABEL_356:
  v10 = (*(_DWORD *)v153)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v153 + 8) + 48LL))(v153);
LABEL_358:
  v155 = v33[10];
  if ( !v155 )
  {
    v156 = 0;
    if ( !v154 )
      goto LABEL_370;
    v10 = (*(_DWORD *)v154)-- == 1;
    if ( v10 )
    {
LABEL_361:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v154 + 8) + 48LL))(v154);
      if ( !v155 )
        goto LABEL_370;
      goto LABEL_368;
    }
LABEL_365:
    if ( !v155 )
      goto LABEL_370;
    goto LABEL_368;
  }
  ++*(_DWORD *)v155;
  if ( v154 )
  {
    v156 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v154, v155);
    v10 = (*(_DWORD *)v154)-- == 1;
    if ( v10 )
      goto LABEL_361;
    goto LABEL_365;
  }
  v156 = 0;
LABEL_368:
  v10 = (*(_DWORD *)v155)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v155 + 8) + 48LL))(v155);
LABEL_370:
  v157 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  if ( v197 )
    ++*v197;
  v158 = v157(1, 1);
  v159 = v151(0, v156, 1, 0, v158, 0);
  v160 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v161 = v190;
  if ( v190 )
    ++*v190;
  v162 = v33[4];
  if ( !v162 )
  {
    v163 = 0;
    if ( !v161 )
      goto LABEL_386;
    v10 = (*v161)-- == 1;
    if ( v10 )
    {
LABEL_377:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v161 + 1) + 48LL))(v161);
      if ( !v162 )
        goto LABEL_386;
      goto LABEL_384;
    }
LABEL_381:
    if ( !v162 )
      goto LABEL_386;
    goto LABEL_384;
  }
  ++*(_DWORD *)v162;
  if ( v161 )
  {
    v163 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v161, v162);
    v10 = (*v161)-- == 1;
    if ( v10 )
      goto LABEL_377;
    goto LABEL_381;
  }
  v163 = 0;
LABEL_384:
  v10 = (*(_DWORD *)v162)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v162 + 8) + 48LL))(v162);
LABEL_386:
  v164 = v33[10];
  if ( !v164 )
  {
    v165 = 0;
    if ( !v163 )
      goto LABEL_398;
    v10 = (*(_DWORD *)v163)-- == 1;
    if ( v10 )
    {
LABEL_389:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v163 + 8) + 48LL))(v163);
      if ( !v164 )
        goto LABEL_398;
      goto LABEL_396;
    }
LABEL_393:
    if ( !v164 )
      goto LABEL_398;
    goto LABEL_396;
  }
  ++*(_DWORD *)v164;
  if ( v163 )
  {
    v165 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v163, v164);
    v10 = (*(_DWORD *)v163)-- == 1;
    if ( v10 )
      goto LABEL_389;
    goto LABEL_393;
  }
  v165 = 0;
LABEL_396:
  v10 = (*(_DWORD *)v164)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v164 + 8) + 48LL))(v164);
LABEL_398:
  v166 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v167 = v192;
  if ( v192 )
    ++*v192;
  v168 = v136[11];
  if ( !v168 )
  {
    v169 = 0;
    if ( !v167 )
      goto LABEL_412;
    v10 = (*v167)-- == 1;
    if ( v10 )
    {
LABEL_403:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v167 + 1) + 48LL))(v167);
      if ( !v168 )
        goto LABEL_412;
      goto LABEL_410;
    }
LABEL_407:
    if ( !v168 )
      goto LABEL_412;
    goto LABEL_410;
  }
  ++*(_DWORD *)v168;
  if ( v167 )
  {
    v169 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v167, v168);
    v10 = (*v167)-- == 1;
    if ( v10 )
      goto LABEL_403;
    goto LABEL_407;
  }
  v169 = 0;
LABEL_410:
  v10 = (*(_DWORD *)v168)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v168 + 8) + 48LL))(v168);
LABEL_412:
  v52 = 1;
  v170 = v166(1, 1, v169);
  v53 = 0;
  v171 = v160(0, v165, 1, 0, v170, 0);
  v172 = v186(v159, v171, 36);
  if ( !v172 )
    goto LABEL_85;
LABEL_432:
  v177 = v196;
  v196 = (_DWORD *)v172;
  if ( v177 )
  {
    v10 = (*v177)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v177 + 1) + 48LL))();
  }
  v178 = v192;
  if ( v192 )
    ++*v192;
  v179 = v136[11];
  if ( v179 )
    ++*(_DWORD *)v179;
  v180 = v197;
  if ( v197 && (++*v197, v178) && v179 )
  {
    v181 = (*(__int64 (__fastcall **)(_DWORD *, __int64, _DWORD *))(qword_180004F70 + 416))(v178, v179, v180);
    v10 = (*v178)-- == 1;
    if ( v10 )
LABEL_446:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v178 + 1) + 48LL))(v178);
  }
  else
  {
    v181 = -1;
    if ( v178 )
    {
      v10 = (*v178)-- == 1;
      if ( v10 )
        goto LABEL_446;
    }
  }
  if ( v179 )
  {
    v10 = (*(_DWORD *)v179)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v179 + 8) + 48LL))(v179);
  }
  if ( v180 )
  {
    v10 = (*v180)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v180 + 1) + 48LL))(v180);
  }
  v33 = v136;
  if ( v181 )
    goto LABEL_454;
LABEL_149:
  v78 = qword_180004F70;
  v79 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_180004F70 + 32);
  v80 = v194;
  if ( v194 )
  {
    ++*v194;
    v78 = qword_180004F70;
  }
  v81 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v78 + 48);
  v82 = *v33;
  if ( *v33 )
  {
    ++*(_DWORD *)v82;
    v83 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v82, 1);
    v10 = (*(_DWORD *)v82)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
  }
  else
  {
    v83 = 0;
  }
  v86 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v87 = (_DWORD *)v33[1];
  if ( v87 )
    ++*v87;
  if ( v196 )
    ++*v196;
  v52 = 1;
  v88 = v86(1, 2);
  v53 = 0;
  v89 = v81(0, v83, 1, 0, v88, 0);
  v90 = v79(v80, v89, 7);
  if ( !v90 )
    goto LABEL_85;
  v91 = v199;
  v199 = (_DWORD *)v90;
  if ( v91 )
  {
    v10 = (*v91)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v91 + 1) + 48LL))();
  }
  v92 = v33[12];
  v185 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_180004F70 + 48);
  if ( v92 )
  {
    ++*(_DWORD *)v92;
    v183 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v92, 1);
    v10 = (*(_DWORD *)v92)-- == 1;
    v93 = v33;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v92 + 8) + 48LL))(v92);
  }
  else
  {
    v93 = v33;
    v183 = 0;
  }
  v101 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *, _DWORD *))(qword_180004F70 + 40);
  v102 = (_DWORD *)v93[13];
  if ( v102 )
    ++*v102;
  v103 = v194;
  if ( v194 )
    ++*v194;
  v104 = (_DWORD *)v93[14];
  if ( v104 )
    ++*v104;
  v105 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v106 = *v93;
  if ( *v93 )
  {
    ++*(_DWORD *)v106;
    v107 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_180004F70 + 96))(v187, v106, 1);
    v10 = (*(_DWORD *)v106)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v106 + 8) + 48LL))(v106);
  }
  else
  {
    v107 = 0;
  }
  v108 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v109 = (_DWORD *)v93[1];
  if ( v109 )
    ++*v109;
  if ( v196 )
    ++*v196;
  v110 = v108(1, 2);
  v111 = v105(0, v107, 1, 0, v110, 0);
  v112 = (_DWORD *)v93[15];
  if ( v112 )
    ++*v112;
  v113 = v199;
  if ( v199 )
    ++*v199;
  v114 = (_DWORD *)v93[16];
  if ( v114 )
    ++*v114;
  v115 = v197;
  if ( v197 )
    ++*v197;
  v116 = (_DWORD *)v93[17];
  if ( v116 )
    ++*v116;
  v117 = v195;
  if ( v195 )
    ++*v195;
  v118 = v101(3, 5, v102, v103, v104, v111, v112, v113, v114, v115, v116, v117);
  v53 = (_DWORD *)v185(0, v183, 0, 1, 0, v118);
  v52 = 2 - (v53 == 0);
  v54 = v190;
  if ( v190 )
  {
LABEL_86:
    v10 = (*v54)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v54 + 1) + 48LL))();
  }
LABEL_88:
  v55 = v191;
  if ( v191 )
  {
    v10 = (*v191)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v55 + 1) + 48LL))();
  }
  v56 = v192;
  if ( v192 )
  {
    v10 = (*v192)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v56 + 1) + 48LL))();
  }
  v57 = v193;
  if ( v193 )
  {
    v10 = (*v193)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v57 + 1) + 48LL))();
  }
  v58 = v194;
  if ( v194 )
  {
    v10 = (*v194)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v58 + 1) + 48LL))();
  }
  v59 = v195;
  if ( v195 )
  {
    v10 = (*v195)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
  }
  v60 = v196;
  if ( v196 )
  {
    v10 = (*v196)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
  }
  v61 = v197;
  if ( v197 )
  {
    v10 = (*v197)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
  }
  v62 = v198;
  if ( v198 && (v10 = *v198 == 1, --*v198, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v62 + 1) + 48LL))();
    v63 = v199;
    if ( !v199 )
      goto LABEL_113;
  }
  else
  {
    v63 = v199;
    if ( !v199 )
      goto LABEL_113;
  }
  v10 = (*v63)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v63 + 1) + 48LL))();
    if ( v52 == 1 )
      goto LABEL_114;
    goto LABEL_120;
  }
LABEL_113:
  if ( v52 == 1 )
  {
LABEL_114:
    (*(void (__fastcall **)(__int64))(qword_180004F70 + 56))(1);
    return 0;
  }
LABEL_120:
  if ( v53 )
    return v53;
  v53 = *(_DWORD **)(qword_180004F70 + 224);
  if ( v53 )
  {
    ++*v53;
    return v53;
  }
  return 0;
}


// 0x180003910 _read_int

void *__fastcall read_int(void *frame, void *args)
{
  _QWORD *v4; // rbx
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_BYTE *, __int64); // rax
  _DWORD *v7; // r9
  __int64 v8; // rax
  int v9; // ebp
  __int64 v10; // rsi
  int v11; // edi
  bool v12; // zf
  __int64 (__fastcall *v13)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v14; // rsi
  __int64 v15; // rdi
  __int64 v16; // rsi
  __int64 v17; // r14
  _DWORD *v18; // rsi
  _DWORD *v19; // rcx
  _DWORD *v20; // rcx
  _DWORD *v21; // r8
  _DWORD *v22; // rcx
  __int64 (__fastcall *v23)(_BYTE *, __int64); // rbp
  __int64 (__fastcall *v24)(__int64, __int64); // rax
  __int64 v25; // rax
  __int64 v26; // rax
  _DWORD *v27; // r9
  __int64 v28; // rax
  __int64 v29; // rsi
  int v30; // edi
  __int64 (__fastcall *v31)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v32; // rdi
  __int64 v33; // rsi
  __int64 (__fastcall *v34)(__int64, __int64); // rax
  __int64 v35; // rax
  __int64 v36; // rax
  __int64 (__fastcall *v37)(_BYTE *, __int64, _DWORD *, __int64); // r15
  _DWORD *v38; // rsi
  __int64 (__fastcall *v39)(__int64, __int64, __int64, __int64); // r12
  __int64 v40; // rdi
  __int64 v41; // r14
  __int64 v42; // rdi
  __int64 v43; // rbx
  __int64 v44; // rax
  __int64 v45; // rax
  __int64 v46; // rsi
  int v47; // edi
  _DWORD *v48; // rcx
  _DWORD *v49; // rcx
  _DWORD *v50; // rcx
  _DWORD *v51; // rcx
  _DWORD *v52; // rcx
  _DWORD *v54; // [rsp+38h] [rbp-90h] BYREF
  _BYTE v55[8]; // [rsp+40h] [rbp-88h] BYREF
  __int64 v56; // [rsp+48h] [rbp-80h]
  _QWORD *v57; // [rsp+58h] [rbp-70h]
  _DWORD *v58; // [rsp+60h] [rbp-68h] BYREF
  _DWORD *v59; // [rsp+68h] [rbp-60h]
  _DWORD *v60; // [rsp+70h] [rbp-58h]
  _DWORD *v61; // [rsp+78h] [rbp-50h]
  _DWORD *v62; // [rsp+80h] [rbp-48h] BYREF
  _DWORD *v63; // [rsp+88h] [rbp-40h] BYREF

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180004F70 + 8))(v55, 0, 64);
  v56 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v57 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v55, args, 3, &v58) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180004F70 + 64);
  if ( v58 )
    ++*v58;
  v7 = (_DWORD *)v4[3];
  if ( v7 )
    ++*v7;
  v8 = v6(v55, 9);
  v9 = 1;
  if ( v8 )
  {
    v10 = v8;
    v11 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v8);
    v12 = (*(_DWORD *)v10)-- == 1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
      if ( v11 != -1 )
      {
LABEL_11:
        if ( v11 )
        {
          v21 = v58;
          if ( !v58 )
          {
            v9 = 1;
            v18 = 0;
            v20 = v59;
            if ( !v59 )
              goto LABEL_94;
            goto LABEL_92;
          }
          ++*v58;
          v22 = v61;
          v61 = v21;
          if ( v22 )
            goto LABEL_42;
          goto LABEL_27;
        }
        v13 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
        v14 = v4[4];
        if ( v14 )
        {
          ++*(_DWORD *)v14;
          v15 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v55, v14, 1);
          v12 = (*(_DWORD *)v14)-- == 1;
          if ( v12 )
          {
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
            v16 = v4[5];
            if ( !v16 )
              goto LABEL_15;
            goto LABEL_30;
          }
        }
        else
        {
          v15 = 0;
        }
        v16 = v4[5];
        if ( !v16 )
        {
LABEL_15:
          v17 = 0;
          if ( !v15 )
            goto LABEL_38;
          v12 = (*(_DWORD *)v15)-- == 1;
          if ( !v12 )
          {
LABEL_17:
            if ( !v16 )
              goto LABEL_38;
LABEL_18:
            v12 = (*(_DWORD *)v16)-- == 1;
            if ( !v12 )
              goto LABEL_38;
LABEL_37:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
            goto LABEL_38;
          }
LABEL_32:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v15 + 8) + 48LL))(v15);
          if ( !v16 )
          {
LABEL_38:
            v24 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
            if ( v59 )
              ++*v59;
            v9 = 1;
            v25 = v24(1, 1);
            v18 = 0;
            v26 = v13(0, v17, 1, 0, v25, 0);
            v21 = (_DWORD *)v26;
            if ( !v26 )
              goto LABEL_90;
            v22 = v61;
            v61 = (_DWORD *)v26;
            if ( v22 )
            {
LABEL_42:
              v12 = (*v22)-- == 1;
              if ( v12 )
                (*(void (**)(void))(*((_QWORD *)v22 + 1) + 48LL))();
              v21 = v61;
              v23 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180004F70 + 64);
              if ( !v61 )
              {
                v27 = (_DWORD *)v4[3];
                if ( !v27 )
                {
LABEL_47:
                  v28 = v23(v55, 9);
                  if ( !v28 )
                    goto LABEL_64;
                  v29 = v28;
                  v30 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v28);
                  v12 = (*(_DWORD *)v29)-- == 1;
                  if ( v12 )
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
                  if ( v30 == -1 )
                    goto LABEL_64;
                  if ( !v30 )
                  {
                    v18 = v60;
                    if ( v60 )
                    {
                      ++*v60;
                      v9 = 2;
                      goto LABEL_90;
                    }
LABEL_64:
                    (*(void (__fastcall **)(_DWORD **, _DWORD **, _DWORD **))(qword_180004F70 + 80))(&v54, &v63, &v62);
                    v36 = qword_180004F70;
                    v37 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *, __int64))(qword_180004F70 + 64);
                    v38 = v54;
                    if ( v54 )
                    {
                      ++*v54;
                      v36 = qword_180004F70;
                    }
                    v39 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(v36 + 40);
                    v40 = v4[7];
                    if ( v40 )
                    {
                      ++*(_DWORD *)v40;
                      v41 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v55, v40, 1);
                      v12 = (*(_DWORD *)v40)-- == 1;
                      if ( v12 )
                      {
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
                        v42 = v4[8];
                        if ( !v42 )
                        {
LABEL_69:
                          v43 = 0;
                          goto LABEL_74;
                        }
LABEL_72:
                        ++*(_DWORD *)v42;
                        v43 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v55, v42, 1);
                        v12 = (*(_DWORD *)v42)-- == 1;
                        if ( v12 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
LABEL_74:
                        v9 = 1;
                        v44 = v39(1, 2, v41, v43);
                        v45 = v37(v55, 10, v38, v44);
                        if ( !v45 )
                          goto LABEL_89;
                        v46 = v45;
                        v47 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v45);
                        v12 = (*(_DWORD *)v46)-- == 1;
                        if ( v12 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
                        if ( v47 == 1 && (v18 = v60) != 0 )
                        {
                          ++*v60;
                          v48 = v54;
                          if ( v54 )
                          {
                            v12 = (*v54)-- == 1;
                            if ( v12 )
                              (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
                          }
                          v49 = v63;
                          if ( v63 )
                          {
                            v12 = (*v63)-- == 1;
                            if ( v12 )
                              (*(void (**)(void))(*((_QWORD *)v49 + 1) + 48LL))();
                          }
                          v50 = v62;
                          v9 = 2;
                          if ( v62 )
                          {
                            v12 = (*v62)-- == 1;
                            if ( v12 )
                            {
                              (*(void (**)(void))(*((_QWORD *)v50 + 1) + 48LL))();
                              v19 = v58;
                              if ( !v58 )
                              {
LABEL_91:
                                v20 = v59;
                                if ( !v59 )
                                  goto LABEL_94;
                                goto LABEL_92;
                              }
                              goto LABEL_22;
                            }
                          }
                        }
                        else
                        {
LABEL_89:
                          (*(void (__fastcall **)(_DWORD *, _DWORD *, _DWORD *))(qword_180004F70 + 136))(v54, v63, v62);
                          v18 = 0;
                        }
                        goto LABEL_90;
                      }
                    }
                    else
                    {
                      v41 = 0;
                    }
                    v42 = v4[8];
                    if ( !v42 )
                      goto LABEL_69;
                    goto LABEL_72;
                  }
                  v31 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
                  v32 = v4[6];
                  if ( v32 )
                  {
                    ++*(_DWORD *)v32;
                    v33 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v55, v32, 1);
                    v12 = (*(_DWORD *)v32)-- == 1;
                    if ( v12 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
                  }
                  else
                  {
                    v33 = 0;
                  }
                  v34 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
                  if ( v61 )
                    ++*v61;
                  v35 = v34(1, 1);
                  v18 = (_DWORD *)v31(0, v33, 1, 0, v35, 0);
                  v9 = 2;
                  if ( !v18 )
                    goto LABEL_64;
LABEL_90:
                  v19 = v58;
                  if ( !v58 )
                    goto LABEL_91;
                  goto LABEL_22;
                }
LABEL_46:
                ++*v27;
                goto LABEL_47;
              }
LABEL_45:
              ++*v21;
              v27 = (_DWORD *)v4[3];
              if ( !v27 )
                goto LABEL_47;
              goto LABEL_46;
            }
LABEL_27:
            v23 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180004F70 + 64);
            goto LABEL_45;
          }
          goto LABEL_18;
        }
LABEL_30:
        ++*(_DWORD *)v16;
        if ( !v15 )
        {
          v17 = 0;
          v12 = (*(_DWORD *)v16)-- == 1;
          if ( !v12 )
            goto LABEL_38;
          goto LABEL_37;
        }
        v17 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 384))(v15, v16);
        v12 = (*(_DWORD *)v15)-- == 1;
        if ( !v12 )
          goto LABEL_17;
        goto LABEL_32;
      }
    }
    else if ( v11 != -1 )
    {
      goto LABEL_11;
    }
  }
  v18 = 0;
  v19 = v58;
  if ( !v58 )
    goto LABEL_91;
LABEL_22:
  v12 = (*v19)-- == 1;
  if ( !v12 )
    goto LABEL_91;
  (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
  v20 = v59;
  if ( !v59 )
    goto LABEL_94;
LABEL_92:
  v12 = (*v20)-- == 1;
  if ( v12 )
    (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
LABEL_94:
  v51 = v60;
  if ( v60 && (v12 = *v60 == 1, --*v60, v12) )
  {
    (*(void (**)(void))(*((_QWORD *)v51 + 1) + 48LL))();
    v52 = v61;
    if ( !v61 )
      goto LABEL_98;
  }
  else
  {
    v52 = v61;
    if ( !v61 )
      goto LABEL_98;
  }
  v12 = (*v52)-- == 1;
  if ( v12 )
  {
    (*(void (**)(void))(*((_QWORD *)v52 + 1) + 48LL))();
    if ( v9 == 1 )
      goto LABEL_99;
    goto LABEL_105;
  }
LABEL_98:
  if ( v9 == 1 )
  {
LABEL_99:
    (*(void (__fastcall **)(__int64))(qword_180004F70 + 56))(1);
    return 0;
  }
LABEL_105:
  if ( v18 )
    return v18;
  v18 = *(_DWORD **)(qword_180004F70 + 224);
  if ( v18 )
  {
    ++*v18;
    return v18;
  }
  return 0;
}


// 0x180003f90 _parse_combo_scores

void *__fastcall parse_combo_scores(void *frame, void *args)
{
  _QWORD *v4; // r13
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  int v7; // edi
  int v8; // ebx
  bool v9; // zf
  __int64 v10; // rsi
  _DWORD *v11; // rsi
  _DWORD *v12; // rcx
  _DWORD *v13; // rcx
  int v14; // edi
  __int64 v15; // rax
  _DWORD *v16; // rcx
  __int64 (__fastcall *v17)(_QWORD, __int64, __int64, __int64, __int64, __int64); // r14
  __int64 v18; // rsi
  __int64 v19; // r15
  _DWORD *v20; // rcx
  __int64 (__fastcall *v21)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v22)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  _DWORD *v23; // rbp
  __int64 v24; // rbx
  __int64 v25; // rsi
  __int64 (__fastcall *v26)(__int64, __int64); // rax
  _DWORD *v27; // r8
  __int64 v28; // rax
  __int64 v29; // rax
  __int64 v30; // rsi
  __int64 (__fastcall *v31)(__int64, __int64); // rax
  _DWORD *v32; // r8
  _DWORD *v33; // r9
  __int64 v34; // rax
  __int64 v35; // rax
  __int64 v36; // rdi
  __int64 v37; // rax
  __int64 v38; // rsi
  _BOOL8 v39; // r14
  __int64 v40; // rax
  _DWORD *v41; // rcx
  _DWORD *v42; // rbp
  _DWORD *v43; // rcx
  __int64 (__fastcall *v44)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r15
  char v45; // al
  __int64 v46; // rbx
  __int64 v47; // rdi
  __int64 v48; // rax
  _DWORD *v49; // rdi
  _DWORD *v50; // rcx
  int v51; // ebx
  __int64 v52; // rdi
  int v53; // ebx
  __int64 (__fastcall *v54)(_BYTE *, __int64); // rax
  _DWORD *v55; // r8
  __int64 v56; // rax
  __int64 v57; // rdi
  int v58; // ebx
  _DWORD *v59; // rax
  _DWORD *v60; // rcx
  __int64 (__fastcall *v61)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v62; // rbx
  __int64 v63; // rdi
  unsigned int (__fastcall *v64)(_BYTE *, __int64, __int64, _DWORD **); // r15
  _DWORD *v65; // rdi
  __int64 v66; // rbp
  __int64 v67; // rbx
  __int64 (__fastcall *v68)(__int64, __int64); // rax
  __int64 v69; // rax
  __int64 v70; // rax
  _DWORD *v71; // rcx
  __int64 (__fastcall *v72)(__int64, __int64); // rax
  _DWORD *v73; // r8
  _DWORD *v74; // r9
  __int64 v75; // rax
  __int64 v76; // rax
  _DWORD *v77; // rcx
  _DWORD *v78; // rcx
  __int64 v79; // rdi
  __int64 (__fastcall *v80)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r15
  _DWORD *v81; // rdi
  __int64 v82; // rbp
  __int64 v83; // rbx
  __int64 v84; // rax
  __int64 v85; // rax
  __int64 v86; // rax
  _DWORD *v87; // rcx
  __int64 v88; // rdi
  __int64 (__fastcall *v89)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r15
  _DWORD *v90; // rdi
  __int64 v91; // rbp
  __int64 v92; // rbx
  __int64 v93; // rax
  __int64 v94; // rax
  __int64 (__fastcall *v95)(_BYTE *, __int64, _DWORD *, __int64); // r15
  _DWORD *v96; // rdi
  __int64 v97; // rbp
  __int64 v98; // rbx
  __int64 v99; // rax
  __int64 v100; // rdi
  int v101; // ebx
  _DWORD *v102; // rcx
  _DWORD *v103; // rcx
  _DWORD *v104; // rcx
  __int64 (__fastcall *v105)(_BYTE *, __int64); // rax
  _DWORD *v106; // r9
  __int64 v107; // rax
  __int64 v108; // rdi
  int v109; // ebx
  _DWORD *v110; // rbp
  _DWORD *v111; // rbx
  __int64 (__fastcall *v112)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v113; // rdi
  __int64 (__fastcall *v114)(__int64, __int64); // rax
  _DWORD *v115; // r8
  __int64 v116; // rax
  __int64 v117; // rax
  __int64 v118; // rdi
  int v119; // r15d
  _DWORD *v120; // rcx
  _DWORD *v121; // rcx
  _DWORD *v122; // rcx
  _DWORD *v123; // rcx
  _DWORD *v124; // rcx
  _DWORD *v125; // rcx
  __int64 v127; // [rsp+20h] [rbp-128h]
  __int64 (__fastcall *v128)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 (__fastcall *v129)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 (__fastcall *v130)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 v131; // [rsp+38h] [rbp-110h]
  int v132; // [rsp+44h] [rbp-104h]
  __int64 v133; // [rsp+48h] [rbp-100h]
  __int64 (__fastcall *v134)(__int64, __int64, __int64); // [rsp+48h] [rbp-100h]
  __int64 (__fastcall *v135)(__int64, __int64, __int64); // [rsp+50h] [rbp-F8h]
  __int64 v136; // [rsp+50h] [rbp-F8h]
  _DWORD *v137; // [rsp+58h] [rbp-F0h] BYREF
  _BYTE v138[8]; // [rsp+60h] [rbp-E8h] BYREF
  __int64 v139; // [rsp+68h] [rbp-E0h]
  _QWORD *v140; // [rsp+78h] [rbp-D0h]
  _DWORD *v141; // [rsp+80h] [rbp-C8h] BYREF
  _DWORD *v142; // [rsp+88h] [rbp-C0h]
  _DWORD *v143; // [rsp+90h] [rbp-B8h]
  _DWORD *v144; // [rsp+98h] [rbp-B0h]
  _DWORD *v145; // [rsp+A0h] [rbp-A8h]
  _DWORD *v146; // [rsp+A8h] [rbp-A0h]
  _DWORD *v147; // [rsp+B0h] [rbp-98h]
  _DWORD *v148; // [rsp+B8h] [rbp-90h]
  _DWORD *v149; // [rsp+C0h] [rbp-88h]
  _DWORD *v150; // [rsp+D0h] [rbp-78h] BYREF
  _DWORD *v151; // [rsp+D8h] [rbp-70h]
  _DWORD *v152; // [rsp+E0h] [rbp-68h] BYREF
  _DWORD *v153; // [rsp+E8h] [rbp-60h] BYREF

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_180004F70 + 8))(v138, 0, 104);
  v139 = (*(__int64 (**)(void))(qword_180004F70 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v140 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_180004F70 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v138, args, 1, &v141) )
    return 0;
  v6 = v141;
  if ( !v141 )
  {
    v8 = 1;
    v11 = 0;
    v12 = v142;
    if ( !v142 )
      goto LABEL_260;
    goto LABEL_11;
  }
  ++*v141;
  v7 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 408))(v6);
  v9 = (*v6)-- == 1;
  if ( v9 )
  {
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v6 + 1) + 48LL))(v6);
    v8 = 1;
    v9 = v7 == 0;
    if ( v7 < 0 )
      goto LABEL_250;
  }
  else
  {
    v8 = 1;
    v9 = v7 == 0;
    if ( v7 < 0 )
      goto LABEL_250;
  }
  if ( v9 )
  {
    v10 = *(_QWORD *)(qword_180004F70 + 232);
    if ( !v10 )
      goto LABEL_250;
  }
  else
  {
    v10 = *(_QWORD *)(qword_180004F70 + 240);
    if ( !v10 )
      goto LABEL_250;
  }
  ++*(_DWORD *)v10;
  v14 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v10);
  v9 = (*(_DWORD *)v10)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
  if ( v14 == -1 )
  {
LABEL_250:
    v11 = 0;
    v20 = v141;
    if ( !v141 )
      goto LABEL_259;
    goto LABEL_251;
  }
  if ( v14 )
  {
    v11 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180004F70 + 40))(3, 0);
    v8 = 2 - (v11 == 0);
    v20 = v141;
    if ( !v141 )
      goto LABEL_259;
LABEL_251:
    v9 = (*v20)-- == 1;
    if ( !v9 )
      goto LABEL_259;
    (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
    v12 = v142;
    if ( v142 )
      goto LABEL_11;
LABEL_260:
    v13 = v143;
    if ( !v143 )
      goto LABEL_263;
LABEL_261:
    v9 = (*v13)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v13 + 1) + 48LL))();
    goto LABEL_263;
  }
  v11 = 0;
  v15 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_180004F70 + 40))(3, 0);
  if ( !v15 )
    goto LABEL_258;
  v16 = v142;
  v142 = (_DWORD *)v15;
  if ( v16 )
  {
    v9 = (*v16)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v16 + 1) + 48LL))();
  }
  v17 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_180004F70 + 48);
  v18 = v4[3];
  if ( v18 )
  {
    ++*(_DWORD *)v18;
    v19 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v18, 1);
    v9 = (*(_DWORD *)v18)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v18 + 8) + 48LL))(v18);
  }
  else
  {
    v19 = 0;
  }
  v21 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
  v22 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
  v23 = v141;
  if ( v141 )
    ++*v141;
  v24 = v4[4];
  if ( v24 )
  {
    ++*(_DWORD *)v24;
    if ( !v23 )
    {
      v25 = 0;
      goto LABEL_43;
    }
    v25 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v23, v24);
    v9 = (*v23)-- == 1;
    if ( v9 )
      goto LABEL_36;
    goto LABEL_40;
  }
  v25 = 0;
  if ( v23 )
  {
    v9 = (*v23)-- == 1;
    if ( v9 )
    {
LABEL_36:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v23 + 1) + 48LL))(v23);
      if ( !v24 )
        goto LABEL_45;
LABEL_43:
      v9 = (*(_DWORD *)v24)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
      goto LABEL_45;
    }
LABEL_40:
    if ( !v24 )
      goto LABEL_45;
    goto LABEL_43;
  }
LABEL_45:
  v26 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v27 = (_DWORD *)v4[5];
  if ( v27 )
    ++*v27;
  v28 = v26(1, 1);
  v29 = v22(0, v25, 1, 0, v28, 0);
  v30 = v21(1, 1, v29);
  v31 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
  v32 = (_DWORD *)v4[6];
  if ( v32 )
    ++*v32;
  v33 = (_DWORD *)v4[7];
  if ( v33 )
    ++*v33;
  v8 = 1;
  v34 = v31(3, 1);
  v127 = v30;
  v11 = 0;
  v35 = v17(0, v19, 1, 1, v127, v34);
  if ( !v35 )
    goto LABEL_258;
  v36 = v35;
  v37 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 400))(v35);
  if ( !v37 )
    goto LABEL_250;
  v38 = v37;
  v9 = (*(_DWORD *)v36)-- == 1;
  if ( v9 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  v132 = 1;
  LODWORD(v39) = 1;
  while ( 1 )
  {
    while ( 1 )
    {
      do
      {
        v40 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 112))(v38);
        if ( !v40 )
        {
          v39 = (*(__int64 (**)(void))(qword_180004F70 + 296))() != 0;
LABEL_247:
          v9 = (*(_DWORD *)v38)-- == 1;
          if ( !v9 )
            goto LABEL_249;
LABEL_248:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v38 + 8) + 48LL))(v38);
          goto LABEL_249;
        }
        if ( (*(unsigned int (__fastcall **)(_BYTE *, __int64, __int64, _DWORD **))(qword_180004F70 + 152))(
               v138,
               v40,
               2,
               &v150) == -1
          || !v150 )
        {
          goto LABEL_247;
        }
        v41 = v143;
        v143 = v150;
        if ( v41 )
        {
          v9 = (*v41)-- == 1;
          if ( v9 )
            (*(void (**)(void))(*((_QWORD *)v41 + 1) + 48LL))();
        }
        v42 = v151;
        if ( !v151 )
          goto LABEL_247;
        v43 = v144;
        v144 = v151;
        if ( !v43 )
        {
          v44 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
LABEL_70:
          ++*v42;
          v45 = 0;
          v46 = v4[8];
          if ( !v46 )
            goto LABEL_74;
          goto LABEL_71;
        }
        v9 = (*v43)-- == 1;
        if ( v9 )
          (*(void (**)(void))(*((_QWORD *)v43 + 1) + 48LL))();
        v42 = v144;
        v44 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
        if ( v144 )
          goto LABEL_70;
        v45 = 1;
        v42 = 0;
        v46 = v4[8];
        if ( !v46 )
          goto LABEL_74;
LABEL_71:
        ++*(_DWORD *)v46;
        if ( v42 )
        {
          v47 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v42, v46);
          v9 = (*v42)-- == 1;
          if ( !v9 )
            goto LABEL_77;
          goto LABEL_76;
        }
LABEL_74:
        v47 = 0;
        if ( v45 )
          goto LABEL_77;
        v9 = (*v42)-- == 1;
        if ( !v9 )
          goto LABEL_77;
LABEL_76:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v42 + 1) + 48LL))(v42);
LABEL_77:
        if ( v46 )
        {
          v9 = (*(_DWORD *)v46)-- == 1;
          if ( v9 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
        }
        v48 = v44(0, v47, 0, 0, 0, 0);
        if ( v48 )
        {
          v49 = (_DWORD *)v48;
          v50 = v145;
          v145 = (_DWORD *)v48;
          if ( !v50 )
            goto LABEL_85;
          v9 = (*v50)-- == 1;
          if ( v9 )
            (*(void (**)(void))(*((_QWORD *)v50 + 1) + 48LL))();
          v49 = v145;
          if ( v145 )
          {
LABEL_85:
            ++*v49;
            v51 = (*(__int64 (__fastcall **)(_DWORD *))(qword_180004F70 + 408))(v49);
            v9 = (*v49)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v49 + 1) + 48LL))(v49);
            if ( v51 >= 0 )
            {
              if ( v51 )
              {
                v52 = *(_QWORD *)(qword_180004F70 + 240);
                if ( !v52 )
                  goto LABEL_247;
              }
              else
              {
                v52 = *(_QWORD *)(qword_180004F70 + 232);
                if ( !v52 )
                  goto LABEL_247;
              }
              ++*(_DWORD *)v52;
              v53 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v52);
              v9 = (*(_DWORD *)v52)-- == 1;
              if ( v9 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v52 + 8) + 48LL))(v52);
              if ( v53 != -1 )
                continue;
            }
          }
        }
        goto LABEL_247;
      }
      while ( v53 );
      v54 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180004F70 + 64);
      v55 = (_DWORD *)v4[9];
      if ( v55 )
        ++*v55;
      if ( v145 )
        ++*v145;
      v56 = v54(v138, 6);
      if ( !v56 )
        goto LABEL_189;
      v57 = v56;
      v58 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v56);
      v9 = (*(_DWORD *)v57)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v57 + 8) + 48LL))(v57);
      if ( v58 == -1 )
        goto LABEL_189;
      if ( v58 )
        break;
      v59 = v143;
      if ( !v143 )
        goto LABEL_189;
      ++*v143;
      v60 = v148;
      v148 = v59;
      if ( v60 )
      {
        v9 = (*v60)-- == 1;
        if ( v9 )
          (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
      }
      v61 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
      v62 = v4[10];
      if ( v62 )
      {
        ++*(_DWORD *)v62;
        v63 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v62, 1);
        v9 = (*(_DWORD *)v62)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
      }
      else
      {
        v63 = 0;
      }
      v68 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
      if ( v145 )
        ++*v145;
      v69 = v68(1, 1);
      v70 = v61(0, v63, 1, 0, v69, 0);
      if ( !v70 )
        goto LABEL_189;
LABEL_127:
      v71 = v149;
      v149 = (_DWORD *)v70;
      if ( v71 )
      {
        v9 = (*v71)-- == 1;
        if ( v9 )
          (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
      }
      if ( v132 != 3 )
      {
        v105 = *(__int64 (__fastcall **)(_BYTE *, __int64))(qword_180004F70 + 64);
        if ( v148 )
          ++*v148;
        v106 = (_DWORD *)v4[12];
        if ( v106 )
          ++*v106;
        v107 = v105(v138, 4);
        if ( !v107 )
          goto LABEL_247;
        v108 = v107;
        v109 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v107);
        v9 = (*(_DWORD *)v108)-- == 1;
        if ( v9 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v108 + 8) + 48LL))(v108);
        if ( v109 )
        {
          if ( v109 == -1 )
            goto LABEL_247;
          v110 = v142;
          if ( v142 )
            ++*v142;
          v111 = v148;
          if ( v148 )
            ++*v148;
          v112 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
          v113 = v4[13];
          if ( v113 )
          {
            ++*(_DWORD *)v113;
            v131 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v113, 1);
            v9 = (*(_DWORD *)v113)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v113 + 8) + 48LL))(v113);
          }
          else
          {
            v131 = 0;
          }
          v114 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
          v115 = (_DWORD *)v4[12];
          if ( v115 )
            ++*v115;
          if ( v149 )
            ++*v149;
          v116 = v114(1, 2);
          v117 = v112(0, v131, 1, 0, v116, 0);
          v118 = v117;
          if ( v110 && v111 && v117 )
          {
            v119 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_180004F70 + 424))(v110, v111, v117);
            v9 = (*v110)-- == 1;
            if ( !v9 )
              goto LABEL_238;
          }
          else
          {
            v119 = -1;
            if ( !v110 )
              goto LABEL_238;
            v9 = (*v110)-- == 1;
            if ( !v9 )
              goto LABEL_238;
          }
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v110 + 1) + 48LL))(v110);
LABEL_238:
          if ( v111 )
          {
            v9 = (*v111)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v111 + 1) + 48LL))(v111);
          }
          if ( v118 )
          {
            v9 = (*(_DWORD *)v118)-- == 1;
            if ( v9 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v118 + 8) + 48LL))(v118);
          }
          if ( v119 )
            goto LABEL_247;
        }
      }
    }
    v128 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
    v64 = *(unsigned int (__fastcall **)(_BYTE *, __int64, __int64, _DWORD **))(qword_180004F70 + 152);
    v65 = v145;
    if ( v145 )
      ++*v145;
    v66 = v4[4];
    if ( !v66 )
    {
      v67 = 0;
      if ( !v65 )
        goto LABEL_135;
      v9 = (*v65)-- == 1;
      if ( !v9 )
      {
LABEL_121:
        if ( !v66 )
          goto LABEL_135;
        goto LABEL_133;
      }
      goto LABEL_117;
    }
    ++*(_DWORD *)v66;
    if ( v65 )
    {
      v67 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v65, v66);
      v9 = (*v65)-- == 1;
      if ( !v9 )
        goto LABEL_121;
LABEL_117:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v65 + 1) + 48LL))(v65);
      if ( !v66 )
        goto LABEL_135;
      goto LABEL_133;
    }
    v67 = 0;
LABEL_133:
    v9 = (*(_DWORD *)v66)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
LABEL_135:
    v72 = *(__int64 (__fastcall **)(__int64, __int64))(qword_180004F70 + 40);
    v73 = (_DWORD *)v4[9];
    if ( v73 )
      ++*v73;
    v74 = (_DWORD *)v4[7];
    if ( v74 )
      ++*v74;
    v75 = v72(1, 2);
    v76 = v128(0, v67, 1, 0, v75, 0);
    if ( v64(v138, v76, 2, &v150) == -1 || !v150 )
      goto LABEL_189;
    v77 = v146;
    v146 = v150;
    if ( v77 )
    {
      v9 = (*v77)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v77 + 1) + 48LL))();
    }
    if ( !v151 )
      goto LABEL_189;
    v78 = v147;
    v147 = v151;
    if ( v78 )
    {
      v9 = (*v78)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v78 + 1) + 48LL))();
    }
    v129 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
    v79 = v4[10];
    if ( v79 )
    {
      ++*(_DWORD *)v79;
      v133 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v79, 1);
      v9 = (*(_DWORD *)v79)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v79 + 8) + 48LL))(v79);
    }
    else
    {
      v133 = 0;
    }
    v135 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
    v80 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
    v81 = v146;
    if ( v146 )
      ++*v146;
    v82 = v4[8];
    if ( !v82 )
    {
      v83 = 0;
      if ( !v81 )
        goto LABEL_166;
      v9 = (*v81)-- == 1;
      if ( !v9 )
      {
LABEL_161:
        if ( !v82 )
          goto LABEL_166;
        goto LABEL_164;
      }
      goto LABEL_157;
    }
    ++*(_DWORD *)v82;
    if ( v81 )
    {
      v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v81, v82);
      v9 = (*v81)-- == 1;
      if ( !v9 )
        goto LABEL_161;
LABEL_157:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v81 + 1) + 48LL))(v81);
      if ( !v82 )
        goto LABEL_166;
      goto LABEL_164;
    }
    v83 = 0;
LABEL_164:
    v9 = (*(_DWORD *)v82)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
LABEL_166:
    v84 = v80(0, v83, 0, 0, 0, 0);
    v85 = v135(1, 1, v84);
    v86 = v129(0, v133, 1, 0, v85, 0);
    if ( !v86 )
      goto LABEL_189;
    v87 = v148;
    v148 = (_DWORD *)v86;
    if ( v87 )
    {
      v9 = (*v87)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v87 + 1) + 48LL))();
    }
    v130 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_180004F70 + 48);
    v88 = v4[10];
    if ( v88 )
    {
      ++*(_DWORD *)v88;
      v136 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v88, 1);
      v9 = (*(_DWORD *)v88)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v88 + 8) + 48LL))(v88);
    }
    else
    {
      v136 = 0;
    }
    v134 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_180004F70 + 40);
    v89 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_180004F70 + 48);
    v90 = v147;
    if ( v147 )
      ++*v147;
    v91 = v4[8];
    if ( !v91 )
    {
      v92 = 0;
      if ( !v90 )
        goto LABEL_188;
      v9 = (*v90)-- == 1;
      if ( !v9 )
      {
LABEL_183:
        if ( !v91 )
          goto LABEL_188;
        goto LABEL_186;
      }
      goto LABEL_179;
    }
    ++*(_DWORD *)v91;
    if ( v90 )
    {
      v92 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_180004F70 + 384))(v90, v91);
      v9 = (*v90)-- == 1;
      if ( !v9 )
        goto LABEL_183;
LABEL_179:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v90 + 1) + 48LL))(v90);
      if ( !v91 )
        goto LABEL_188;
      goto LABEL_186;
    }
    v92 = 0;
LABEL_186:
    v9 = (*(_DWORD *)v91)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v91 + 8) + 48LL))(v91);
LABEL_188:
    v93 = v89(0, v92, 0, 0, 0, 0);
    v94 = v134(1, 1, v93);
    v70 = v130(0, v136, 1, 0, v94, 0);
    if ( v70 )
      goto LABEL_127;
LABEL_189:
    (*(void (__fastcall **)(_DWORD **, _DWORD **, _DWORD **))(qword_180004F70 + 80))(&v137, &v153, &v152);
    v95 = *(__int64 (__fastcall **)(_BYTE *, __int64, _DWORD *, __int64))(qword_180004F70 + 64);
    v96 = v137;
    if ( v137 )
      ++*v137;
    v97 = v4[11];
    if ( v97 )
    {
      ++*(_DWORD *)v97;
      v98 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_180004F70 + 96))(v138, v97, 1);
      v9 = (*(_DWORD *)v97)-- == 1;
      if ( v9 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
    }
    else
    {
      v98 = 0;
    }
    v99 = v95(v138, 10, v96, v98);
    if ( !v99 )
      break;
    v100 = v99;
    v101 = (*(__int64 (__fastcall **)(__int64))(qword_180004F70 + 408))(v99);
    v9 = (*(_DWORD *)v100)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v100 + 8) + 48LL))(v100);
    if ( v101 != 1 )
      break;
    v102 = v137;
    if ( v137 )
    {
      v9 = (*v137)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v102 + 1) + 48LL))();
    }
    v103 = v153;
    if ( v153 )
    {
      v9 = (*v153)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v103 + 1) + 48LL))();
    }
    v104 = v152;
    if ( v152 )
    {
      v9 = (*v152)-- == 1;
      if ( v9 )
        (*(void (**)(void))(*((_QWORD *)v104 + 1) + 48LL))();
    }
    v132 = 3;
  }
  (*(void (__fastcall **)(_DWORD *, _DWORD *, _DWORD *))(qword_180004F70 + 136))(v137, v153, v152);
  v9 = (*(_DWORD *)v38)-- == 1;
  if ( v9 )
    goto LABEL_248;
LABEL_249:
  v8 = 1;
  if ( v39 )
    goto LABEL_250;
  v11 = v142;
  if ( v142 )
    ++*v142;
  v8 = 2;
  if ( !v11 )
    v8 = 1;
LABEL_258:
  v20 = v141;
  if ( v141 )
    goto LABEL_251;
LABEL_259:
  v12 = v142;
  if ( !v142 )
    goto LABEL_260;
LABEL_11:
  v9 = (*v12)-- == 1;
  if ( !v9 )
    goto LABEL_260;
  (*(void (**)(void))(*((_QWORD *)v12 + 1) + 48LL))();
  v13 = v143;
  if ( v143 )
    goto LABEL_261;
LABEL_263:
  v120 = v144;
  if ( v144 )
  {
    v9 = (*v144)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v120 + 1) + 48LL))();
  }
  v121 = v145;
  if ( v145 )
  {
    v9 = (*v145)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v121 + 1) + 48LL))();
  }
  v122 = v146;
  if ( v146 )
  {
    v9 = (*v146)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v122 + 1) + 48LL))();
  }
  v123 = v147;
  if ( v147 )
  {
    v9 = (*v147)-- == 1;
    if ( v9 )
      (*(void (**)(void))(*((_QWORD *)v123 + 1) + 48LL))();
  }
  v124 = v148;
  if ( v148 )
  {
    v9 = (*v148)-- == 1;
    if ( v9 )
    {
      (*(void (**)(void))(*((_QWORD *)v124 + 1) + 48LL))();
      v125 = v149;
      if ( !v149 )
        goto LABEL_279;
LABEL_278:
      v9 = (*v125)-- == 1;
      if ( !v9 )
        goto LABEL_279;
      (*(void (**)(void))(*((_QWORD *)v125 + 1) + 48LL))();
      if ( v8 != 1 )
        goto LABEL_286;
LABEL_280:
      (*(void (__fastcall **)(__int64))(qword_180004F70 + 56))(1);
      return 0;
    }
  }
  v125 = v149;
  if ( v149 )
    goto LABEL_278;
LABEL_279:
  if ( v8 == 1 )
    goto LABEL_280;
LABEL_286:
  if ( !v11 )
  {
    v11 = *(_DWORD **)(qword_180004F70 + 224);
    if ( v11 )
    {
      ++*v11;
      return v11;
    }
    return 0;
  }
  return v11;
}


// 0x180005080 nullsub_1

void nullsub_1()
{
  ;
}


// 0x1800050a0 nullsub_2

__int64 nullsub_2()
{
  _BYTE retaddr[16]; // [rsp+0h] [rbp+0h]

  return MK_FP(*(_WORD *)retaddr, *(_QWORD *)retaddr)();
}
