// 0x180
// positive sp value has been detected, the output may be wrong!
_DWORD *__fastcall start(__int64 a1, _DWORD *a2)
{
  __int64 v2; // rbp
  unsigned int (__fastcall *v3)(__int64, _DWORD *, _DWORD *, _QWORD *, __int64, _DWORD **); // rax
  __int64 v4; // rdx
  __int64 v5; // rdi
  int v6; // ebx
  __int64 *v7; // rbp
  int v8; // eax
  _DWORD *v9; // rcx
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, _QWORD, __int64, _QWORD, __int64, __int64); // r15
  __int64 v12; // rsi
  __int64 v13; // r14
  _DWORD *v14; // rsi
  __int64 v15; // rax
  _DWORD *v16; // rcx
  _DWORD *v17; // rcx
  __int64 (__fastcall *v18)(__int64, __int64, __int64, __int64, __int64); // r12
  __int64 (__fastcall *v19)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v20; // rbx
  __int64 v21; // rsi
  void (__fastcall *v22)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v23; // r8
  __int64 v24; // rax
  _DWORD *v25; // r9
  __int64 v26; // rsi
  void (__fastcall *v27)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v28; // r8
  _DWORD *v29; // r9
  __int64 v30; // rax
  _DWORD *v31; // rcx
  __int64 (__fastcall *v32)(__int64, _QWORD, __int64, _QWORD, __int64, __int64); // r15
  __int64 v33; // rsi
  __int64 v34; // r14
  __int64 (__fastcall *v35)(__int64, __int64, __int64, __int64, __int64); // r12
  __int64 (__fastcall *v36)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v37; // rbx
  __int64 v38; // rsi
  void (__fastcall *v39)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v40; // r8
  __int64 v41; // rax
  _DWORD *v42; // r9
  __int64 v43; // rsi
  void (__fastcall *v44)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v45; // r8
  _DWORD *v46; // r9
  __int64 v47; // rax
  _DWORD *v48; // rcx
  __int64 (__fastcall *v49)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v50; // rsi
  __int64 v51; // rax
  void (__fastcall *v52)(__int64, _QWORD, __int64, __int64, __int64); // r13
  __int64 (__fastcall *v53)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v54; // rsi
  __int64 v55; // rsi
  __int64 v56; // r15
  void (__fastcall *v57)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v58; // r8
  __int64 v59; // rax
  __int64 v60; // rax
  _DWORD *v61; // rcx
  __int64 v62; // rax
  __int64 (__fastcall *v63)(__int64, _DWORD *, _DWORD *, _QWORD, _QWORD, __int64); // rcx
  _DWORD *v64; // r12
  void (__fastcall *v65)(__int64, _DWORD *, __int64, __int64, _DWORD *, __int64); // rdx
  _DWORD *v66; // r15
  __int64 (__fastcall *v67)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v68; // rbx
  __int64 v69; // rdx
  __int64 v70; // rsi
  void (__fastcall *v71)(__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64); // rax
  _DWORD *v72; // r8
  __int64 v73; // rax
  _DWORD *v74; // r13
  __int64 v75; // rbx
  __int64 v76; // rdx
  __int64 v77; // rsi
  void (__fastcall *v78)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v79; // r8
  __int64 v80; // rdx
  _DWORD *v81; // r14
  _DWORD *v82; // rsi
  int v83; // eax
  __int64 v84; // rdx
  __int64 v85; // rsi
  __int64 v86; // rcx
  __int64 v87; // rax
  __int64 v88; // rdi
  __int64 v89; // rsi
  __int64 v90; // rbp
  _DWORD *v91; // rcx
  _DWORD *v92; // rcx
  _DWORD *v93; // rcx
  __int64 v95; // rbp
  __int64 v96; // rax
  __int64 v97; // rax
  __int64 v98; // rdx
  __int64 v99; // rbp
  __int64 v100; // [rsp-B0h] [rbp-B0h]
  __int64 (__fastcall *v101)(__int64, _DWORD *, _DWORD *, _QWORD, _QWORD, __int64); // [rsp-B0h] [rbp-B0h]
  _QWORD v102[4]; // [rsp-A8h] [rbp-A8h] BYREF
  _DWORD *v103; // [rsp-88h] [rbp-88h] BYREF
  _DWORD *v104; // [rsp-80h] [rbp-80h]
  _DWORD *v105; // [rsp-78h] [rbp-78h]
  _DWORD *v106; // [rsp-70h] [rbp-70h]
  _DWORD *v107; // [rsp-68h] [rbp-68h]
  __int64 v108; // [rsp-58h] [rbp-58h]
  __int64 v109; // [rsp-50h] [rbp-50h]
  void (__fastcall *v110)(__int64, _DWORD *, __int64, __int64, _DWORD *, __int64); // [rsp-48h] [rbp-48h]

  v2 = *(_QWORD *)(a1 + 8LL * *(_QWORD *)(a1 + 16) + 16);
  v102[3] = v2;
  v3 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, _QWORD *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a2 )
    ++*a2;
  if ( v3(a1, a2, a2, v102, 2, &v103) )
    return 0;
  v5 = (__int64)v104;
  v6 = 1;
  if ( !v104 )
    goto LABEL_17;
  v7 = (__int64 *)(v2 + 24);
  ++*v104;
  v8 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, __int64))(qword_3F30 + 408))(v5, a2, v4, v5);
  if ( v8 < 0 )
    goto LABEL_17;
  if ( !v8 )
  {
    v10 = (*(_DWORD *)v5)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(v5, a2, v4, v5);
    v14 = 0;
    v15 = (*(__int64 (__fastcall **)(__int64, _QWORD, _QWORD, __int64))(qword_3F30 + 40))(v5, 0, 0, 3);
    if ( !v15 )
      goto LABEL_140;
    v5 = v15;
    if ( (*(int (__fastcall **)(__int64, _QWORD, __int64, __int64))(qword_3F30 + 408))(v15, 0, v4, v15) < 0 )
    {
LABEL_17:
      v14 = 0;
      v16 = v103;
      if ( !v103 )
        goto LABEL_141;
      goto LABEL_18;
    }
  }
  v9 = v104;
  v104 = (_DWORD *)v5;
  if ( v9 )
  {
    v10 = (*v9)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v9 + 1) + 48LL))();
  }
  v11 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, __int64))(qword_3F30 + 48);
  v12 = *v7;
  if ( *v7 )
  {
    ++*(_DWORD *)v12;
    v13 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
            v5,
            v12,
            v12,
            v102,
            1);
    v10 = (*(_DWORD *)v12)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v12 + 8) + 48LL))(v5, v12, v4, v12);
  }
  else
  {
    v13 = 0;
  }
  v18 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v19 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v5 = (__int64)v104;
  if ( v104 )
    ++*v104;
  v20 = v7[1];
  if ( !v20 )
  {
    v21 = 0;
    if ( !v5 )
      goto LABEL_33;
    v10 = (*(_DWORD *)v5)-- == 1;
    if ( v10 )
      goto LABEL_27;
LABEL_31:
    if ( !v20 )
      goto LABEL_33;
LABEL_32:
    v10 = (*(_DWORD *)v20)-- == 1;
    if ( !v10 )
      goto LABEL_33;
LABEL_49:
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v20 + 8) + 48LL))(v5, v21, v4, v20);
    goto LABEL_33;
  }
  ++*(_DWORD *)v20;
  if ( !v5 )
  {
    v21 = 0;
    v10 = (*(_DWORD *)v20)-- == 1;
    if ( !v10 )
      goto LABEL_33;
    goto LABEL_49;
  }
  v21 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v5, v12, v20, v5);
  v10 = (*(_DWORD *)v5)-- == 1;
  if ( !v10 )
    goto LABEL_31;
LABEL_27:
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(v5, v21, v4, v5);
  if ( v20 )
    goto LABEL_32;
LABEL_33:
  v22 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v23 = (_DWORD *)v7[2];
  if ( v23 )
    ++*v23;
  v22(v5, v21, 1, 1);
  v24 = v19(v5, v21, v21, 0, 1, 0);
  v25 = (_DWORD *)v7[3];
  if ( v25 )
    ++*v25;
  v26 = v18(v5, v21, 2, 1, v24);
  v27 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v28 = (_DWORD *)v7[4];
  if ( v28 )
    ++*v28;
  v29 = (_DWORD *)v7[5];
  if ( v29 )
    ++*v29;
  v6 = 1;
  v27(v5, v26, 1, 3);
  v14 = 0;
  v30 = v11(v5, 0, v13, 0, 1, 1);
  if ( !v30 )
    goto LABEL_140;
  v31 = v105;
  v105 = (_DWORD *)v30;
  if ( v31 )
  {
    v10 = (*v31)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v31 + 1) + 48LL))();
  }
  v32 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, __int64))(qword_3F30 + 48);
  v33 = *v7;
  if ( *v7 )
  {
    ++*(_DWORD *)v33;
    v34 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
            v5,
            v33,
            v33,
            v102,
            1);
    v10 = (*(_DWORD *)v33)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v33 + 8) + 48LL))(v5, v33, v4, v33);
  }
  else
  {
    v34 = 0;
  }
  v35 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v36 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v5 = (__int64)v104;
  if ( v104 )
    ++*v104;
  v37 = v7[1];
  if ( !v37 )
  {
    v38 = 0;
    if ( !v5 )
      goto LABEL_62;
    v10 = (*(_DWORD *)v5)-- == 1;
    if ( v10 )
      goto LABEL_56;
LABEL_60:
    if ( !v37 )
      goto LABEL_62;
LABEL_61:
    v10 = (*(_DWORD *)v37)-- == 1;
    if ( !v10 )
      goto LABEL_62;
LABEL_78:
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v37 + 8) + 48LL))(v5, v38, v4, v37);
    goto LABEL_62;
  }
  ++*(_DWORD *)v37;
  if ( !v5 )
  {
    v38 = 0;
    v10 = (*(_DWORD *)v37)-- == 1;
    if ( !v10 )
      goto LABEL_62;
    goto LABEL_78;
  }
  v38 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v5, v33, v37, v5);
  v10 = (*(_DWORD *)v5)-- == 1;
  if ( !v10 )
    goto LABEL_60;
LABEL_56:
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(v5, v38, v4, v5);
  if ( v37 )
    goto LABEL_61;
LABEL_62:
  v39 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v40 = (_DWORD *)v7[6];
  if ( v40 )
    ++*v40;
  v39(v5, v38, 1, 1);
  v41 = v36(v5, v38, v38, 0, 1, 0);
  v42 = (_DWORD *)v7[7];
  if ( v42 )
    ++*v42;
  v43 = v35(v5, v38, 2, 1, v41);
  v44 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v45 = (_DWORD *)v7[4];
  if ( v45 )
    ++*v45;
  v46 = (_DWORD *)v7[5];
  if ( v46 )
    ++*v46;
  v6 = 1;
  v44(v5, v43, 1, 3);
  v14 = 0;
  v47 = v32(v5, 0, v34, 0, 1, 1);
  if ( !v47 )
    goto LABEL_140;
  v48 = v106;
  v106 = (_DWORD *)v47;
  if ( v48 )
  {
    v10 = (*v48)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
  }
  v49 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v50 = v7[8];
  if ( v50 )
  {
    ++*(_DWORD *)v50;
    v51 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
            v5,
            v50,
            v50,
            v102,
            1);
    v10 = (*(_DWORD *)v50)-- == 1;
    v100 = v51;
    if ( v10 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v50 + 8) + 48LL))(v5, v50, v4, v50);
  }
  else
  {
    v100 = 0;
  }
  v52 = *(void (__fastcall **)(__int64, _QWORD, __int64, __int64, __int64))(qword_3F30 + 40);
  v53 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v54 = v7[9];
  if ( v54 )
  {
    ++*(_DWORD *)v54;
    v5 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
           v5,
           v54,
           v54,
           v102,
           1);
    v10 = (*(_DWORD *)v54)-- == 1;
    if ( v10 )
    {
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v54 + 8) + 48LL))(v5, v54, v4, v54);
      v55 = v7[10];
      if ( !v55 )
        goto LABEL_83;
      goto LABEL_89;
    }
  }
  else
  {
    v5 = 0;
  }
  v55 = v7[10];
  if ( !v55 )
  {
LABEL_83:
    v56 = 0;
    if ( !v5 )
      goto LABEL_96;
    v10 = (*(_DWORD *)v5)-- == 1;
    if ( !v10 )
    {
LABEL_85:
      if ( !v55 )
        goto LABEL_96;
      goto LABEL_94;
    }
LABEL_91:
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(v5, v55, v4, v5);
    if ( !v55 )
      goto LABEL_96;
    goto LABEL_94;
  }
LABEL_89:
  ++*(_DWORD *)v55;
  if ( v5 )
  {
    v56 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v5, v55, v55, v5);
    v10 = (*(_DWORD *)v5)-- == 1;
    if ( !v10 )
      goto LABEL_85;
    goto LABEL_91;
  }
  v56 = 0;
LABEL_94:
  v10 = (*(_DWORD *)v55)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v55 + 8) + 48LL))(v5, v55, v4, v55);
LABEL_96:
  v57 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v58 = (_DWORD *)v7[11];
  if ( v58 )
    ++*v58;
  v6 = 1;
  v57(v5, v55, 1, 1);
  v14 = 0;
  v59 = v53(v5, 0, v56, 0, 1, 0);
  v52(v5, 0, 1, 1, v59);
  v60 = v49(v5, 0, v100, 0, 1, 0);
  if ( v60 )
  {
    v61 = v107;
    v107 = (_DWORD *)v60;
    if ( v61 )
    {
      v10 = (*v61)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v61 + 1) + 48LL))();
    }
    v62 = qword_3F30;
    v63 = *(__int64 (__fastcall **)(__int64, _DWORD *, _DWORD *, _QWORD, _QWORD, __int64))(qword_3F30 + 48);
    v64 = v103;
    if ( v103 )
    {
      ++*v103;
      v62 = qword_3F30;
    }
    v65 = *(void (__fastcall **)(__int64, _DWORD *, __int64, __int64, _DWORD *, __int64))(v62 + 40);
    v66 = (_DWORD *)v7[12];
    if ( v66 )
    {
      ++*v66;
      v62 = qword_3F30;
    }
    v67 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v62 + 48);
    v68 = v7[13];
    v101 = v63;
    v110 = v65;
    if ( v68 )
    {
      ++*(_DWORD *)v68;
      v70 = (*(__int64 (__fastcall **)(__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), _QWORD, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
              v67,
              0,
              v68,
              v102,
              1);
      v10 = (*(_DWORD *)v68)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64))(*(_QWORD *)(v68 + 8) + 48LL))(
          v67,
          v70,
          v69,
          v68);
    }
    else
    {
      v70 = 0;
    }
    v71 = *(void (__fastcall **)(__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64))(qword_3F30 + 40);
    v72 = (_DWORD *)v7[5];
    if ( v72 )
      ++*v72;
    if ( v105 )
      ++*v105;
    v71(v67, v70, 2, 1);
    v73 = v67(v67, v70, v70, 0, 1, 0);
    v74 = (_DWORD *)v7[14];
    if ( v74 )
      ++*v74;
    v5 = *(_QWORD *)(qword_3F30 + 48);
    v75 = v7[13];
    v109 = v73;
    if ( v75 )
    {
      ++*(_DWORD *)v75;
      v77 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
              v5,
              v70,
              v75,
              v102,
              1);
      v10 = (*(_DWORD *)v75)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v75 + 8) + 48LL))(v5, v77, v76, v75);
    }
    else
    {
      v77 = 0;
    }
    v78 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
    v79 = (_DWORD *)v7[15];
    if ( v79 )
      ++*v79;
    if ( v106 )
      ++*v106;
    v78(v5, v77, 2, 1);
    ((void (__fastcall *)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))v5)(v5, v77, v77, 0, 1, 0);
    v81 = (_DWORD *)v7[16];
    if ( v81 )
      ++*v81;
    v82 = v107;
    if ( v107
      && (++*v107,
          v83 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(qword_3F30 + 408))(v5, v82, v80, v82),
          v83 >= 0) )
    {
      if ( !v83 )
      {
        v10 = (*v82)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v82 + 1) + 48LL))(
            v5,
            v82,
            v84,
            v82);
        v5 = *(_QWORD *)(qword_3F30 + 48);
        v85 = v7[17];
        if ( v85 )
        {
          ++*(_DWORD *)v85;
          v86 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD *, __int64))(qword_3F30 + 96))(
                  v5,
                  v85,
                  v85,
                  v102,
                  1);
          v10 = (*(_DWORD *)v85)-- == 1;
          if ( v10 )
          {
            v87 = *(_QWORD *)(v85 + 8);
            v108 = v5;
            v88 = v86;
            (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(v87 + 48))(v86, v85, v84, v85);
            v86 = v88;
            v5 = v108;
            v89 = v7[18];
            if ( !v89 )
              goto LABEL_134;
            goto LABEL_163;
          }
        }
        else
        {
          v86 = 0;
        }
        v89 = v7[18];
        if ( !v89 )
        {
LABEL_134:
          v90 = 0;
          if ( !v86 )
          {
LABEL_170:
            v82 = 0;
            v97 = ((__int64 (__fastcall *)(__int64, _QWORD, __int64, _QWORD, _QWORD, _QWORD))v5)(v5, 0, v90, 0, 0, 0);
            if ( v97 )
            {
              v99 = v97;
              v82 = 0;
              if ( (*(int (__fastcall **)(__int64, _QWORD, __int64, __int64))(qword_3F30 + 408))(v5, 0, v98, v97) >= 0 )
                v82 = (_DWORD *)v99;
            }
            goto LABEL_139;
          }
          v10 = (*(_DWORD *)v86)-- == 1;
          if ( !v10 )
          {
LABEL_136:
            if ( !v89 )
              goto LABEL_170;
LABEL_168:
            v10 = (*(_DWORD *)v89)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v89 + 8) + 48LL))(
                v5,
                v89,
                v84,
                v89);
            goto LABEL_170;
          }
LABEL_165:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v86 + 8) + 48LL))(v5);
          if ( !v89 )
            goto LABEL_170;
          goto LABEL_168;
        }
LABEL_163:
        ++*(_DWORD *)v89;
        if ( !v86 )
        {
          v90 = 0;
          goto LABEL_168;
        }
        v95 = v86;
        v96 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_3F30 + 384))(v5, v89, v89);
        v86 = v95;
        v90 = v96;
        v10 = (*(_DWORD *)v86)-- == 1;
        if ( !v10 )
          goto LABEL_136;
        goto LABEL_165;
      }
    }
    else
    {
      v82 = 0;
    }
LABEL_139:
    v110(v5, v82, 3, 3, v66, v109);
    v14 = (_DWORD *)v101(v5, v82, v64, 0, 0, 1);
    v6 = 2 - (v14 == 0);
  }
LABEL_140:
  v16 = v103;
  if ( !v103 )
  {
LABEL_141:
    v17 = v104;
    if ( !v104 )
      goto LABEL_144;
    goto LABEL_142;
  }
LABEL_18:
  v10 = (*v16)-- == 1;
  if ( !v10 )
    goto LABEL_141;
  (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v16 + 1) + 48LL))(v5, v14);
  v17 = v104;
  if ( !v104 )
    goto LABEL_144;
LABEL_142:
  v10 = (*v17)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
LABEL_144:
  v91 = v105;
  if ( v105 )
  {
    v10 = (*v105)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v91 + 1) + 48LL))();
  }
  v92 = v106;
  if ( v106 && (v10 = *v106 == 1, --*v106, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v92 + 1) + 48LL))();
    v93 = v107;
    if ( !v107 )
      goto LABEL_151;
  }
  else
  {
    v93 = v107;
    if ( !v107 )
      goto LABEL_151;
  }
  v10 = (*v93)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*((_QWORD *)v93 + 1) + 48LL))();
    if ( v6 == 1 )
      goto LABEL_152;
    goto LABEL_158;
  }
LABEL_151:
  if ( v6 == 1 )
  {
LABEL_152:
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(qword_3F30 + 56))(v5, v14, v4, 1);
    return 0;
  }
LABEL_158:
  if ( v14 )
    return v14;
  v14 = *(_DWORD **)(qword_3F30 + 224);
  if ( v14 )
  {
    ++*v14;
    return v14;
  }
  return 0;
}

// 0xbf0
__int64 __fastcall sub_BF0(__int64 a1, __int64 a2, _DWORD *a3, __int64 a4)
{
  _QWORD *v6; // rbx
  unsigned int (__fastcall *v7)(__int64, _DWORD *, _DWORD *, char *, __int64, _DWORD **); // rax
  __int64 v8; // rdx
  __int64 v9; // rsi
  __int64 (__fastcall *v10)(__int64, __int64, __int64, _QWORD, __int64, __int64); // r15
  __int64 v11; // rsi
  __int64 v12; // r14
  bool v13; // zf
  __int64 (__fastcall *v14)(__int64, _DWORD *, __int64, __int64, __int64); // r13
  _DWORD *v15; // rsi
  __int64 v16; // rdi
  __int64 v17; // r12
  __int64 v18; // rsi
  void (__fastcall *v19)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v20; // r8
  _DWORD *v21; // r9
  __int64 v22; // rax
  __int64 v23; // rdx
  _DWORD *v24; // rcx
  char v26[8]; // [rsp+30h] [rbp-68h] BYREF
  __int64 v27; // [rsp+38h] [rbp-60h]
  _QWORD *v28; // [rsp+48h] [rbp-50h]
  _DWORD *v29; // [rsp+50h] [rbp-48h] BYREF

  (*(void (__fastcall **)(__int64, _DWORD *, _QWORD, char *, __int64))(qword_3F30 + 8))(a4, a3, 0, v26, 40);
  v27 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v6 = *(_QWORD **)(a4 + 8LL * *(_QWORD *)(a4 + 16) + 16);
  v28 = v6;
  v7 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, char *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a3 )
    ++*a3;
  if ( v7(a4, a3, a3, v26, 1, &v29) )
    return 0;
  v10 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, __int64))(qword_3F30 + 48);
  v11 = v6[3];
  if ( v11 )
  {
    ++*(_DWORD *)v11;
    v12 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
            a4,
            v11,
            v11,
            v26,
            1);
    v13 = (*(_DWORD *)v11)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v11 + 8) + 48LL))(a4, v11, v8, v11);
  }
  else
  {
    v12 = 0;
  }
  v14 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, __int64, __int64))(qword_3F30 + 40);
  v15 = v29;
  if ( v29 )
    ++*v29;
  v16 = v6[4];
  if ( v16 )
  {
    ++*(_DWORD *)v16;
    if ( v15 )
    {
      v17 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(qword_3F30 + 384))(v16, v15, v16, v15);
      v13 = (*v15)-- == 1;
      if ( v13 )
        goto LABEL_17;
      goto LABEL_18;
    }
    v17 = 0;
    v13 = (*(_DWORD *)v16)-- == 1;
    if ( v13 )
LABEL_29:
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16, v15, v8, v16);
  }
  else
  {
    v17 = 0;
    if ( v15 )
    {
      v13 = (*v15)-- == 1;
      if ( v13 )
LABEL_17:
        (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v15 + 1) + 48LL))(v16, v15, v8, v15);
LABEL_18:
      if ( !v16 )
        goto LABEL_20;
      v13 = (*(_DWORD *)v16)-- == 1;
      if ( !v13 )
        goto LABEL_20;
      goto LABEL_29;
    }
  }
LABEL_20:
  v18 = v14(v16, v15, 1, 1, v17);
  v19 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v20 = (_DWORD *)v6[5];
  if ( v20 )
    ++*v20;
  v21 = (_DWORD *)v6[6];
  if ( v21 )
    ++*v21;
  v19(v16, v18, 1, 3);
  v22 = v10(v16, v18, v12, 0, 1, 1);
  v9 = v22;
  v24 = v29;
  if ( v29 && (v13 = *v29 == 1, --*v29, v13) )
  {
    (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v24 + 1) + 48LL))(v16, v22);
    if ( v9 )
      return v9;
  }
  else if ( v22 )
  {
    return v9;
  }
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 56))(v16, v9, v23, 1);
  return 0;
}

// 0xdf0
_DWORD *__fastcall sub_DF0(__int64 a1, __int64 a2, _DWORD *a3, __int64 a4)
{
  _QWORD *v6; // rbp
  unsigned int (__fastcall *v7)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **); // rax
  __int64 v8; // rdx
  _DWORD *result; // rax
  _DWORD *v10; // rbx
  __int64 v11; // rdi
  __int64 v12; // rsi
  int v13; // r14d
  bool v14; // zf
  __int64 v15; // rsi
  _DWORD *v16; // rcx
  __int64 v17; // rax
  _DWORD *v18; // rbx
  __int64 v19; // rsi
  int v20; // ebp
  _BYTE v21[8]; // [rsp+20h] [rbp-58h] BYREF
  __int64 v22; // [rsp+28h] [rbp-50h]
  _QWORD *v23; // [rsp+38h] [rbp-40h]
  _DWORD *v24; // [rsp+40h] [rbp-38h] BYREF

  (*(void (__fastcall **)(__int64, _DWORD *, _QWORD, _BYTE *, __int64))(qword_3F30 + 8))(a4, a3, 0, v21, 40);
  v22 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v6 = *(_QWORD **)(a4 + 8LL * *(_QWORD *)(a4 + 16) + 16);
  v23 = v6;
  v7 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a3 )
    ++*a3;
  if ( v7(a4, a3, a3, v21, 1, &v24) )
    return 0;
  v10 = v24;
  if ( v24 )
    ++*v24;
  v11 = v6[4];
  if ( v11 )
    ++*(_DWORD *)v11;
  v12 = v6[3];
  if ( v12 && (++*(_DWORD *)v12, v10) && v11 )
  {
    v13 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *, __int64))(qword_3F30 + 416))(
            v11,
            v12,
            v11,
            v10,
            v12);
    v14 = (*v10)-- == 1;
    if ( v14 )
LABEL_16:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v10 + 1) + 48LL))(v11, v12, v8, v10);
  }
  else
  {
    v13 = -1;
    if ( v10 )
    {
      v14 = (*v10)-- == 1;
      if ( v14 )
        goto LABEL_16;
    }
  }
  if ( v11 && (v14 = *(_DWORD *)v11 == 1, --*(_DWORD *)v11, v14) )
  {
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11, v12, v8, v11);
    if ( !v12 )
    {
LABEL_21:
      v15 = 0;
      if ( v13 )
        goto LABEL_22;
      goto LABEL_29;
    }
  }
  else if ( !v12 )
  {
    goto LABEL_21;
  }
  v14 = (*(_DWORD *)v12)-- == 1;
  if ( !v14 )
    goto LABEL_21;
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v12 + 8) + 48LL))(v11, v12, v8, v12);
  v15 = 0;
  if ( v13 )
  {
LABEL_22:
    v16 = v24;
    if ( !v24 )
      goto LABEL_48;
    goto LABEL_23;
  }
LABEL_29:
  v18 = v24;
  if ( v24 )
    ++*v24;
  v11 = v6[5];
  if ( v11 )
    ++*(_DWORD *)v11;
  v19 = v6[3];
  if ( v19 && (++*(_DWORD *)v19, v18) && v11 )
  {
    v20 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *, __int64))(qword_3F30 + 416))(
            v11,
            v19,
            v11,
            v18,
            v19);
    v14 = (*v18)-- == 1;
    if ( v14 )
LABEL_40:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v18 + 1) + 48LL))(v11, v19, v8, v18);
  }
  else
  {
    v20 = -1;
    if ( v18 )
    {
      v14 = (*v18)-- == 1;
      if ( v14 )
        goto LABEL_40;
    }
  }
  if ( v11 )
  {
    v14 = (*(_DWORD *)v11)-- == 1;
    if ( v14 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11, v19, v8, v11);
  }
  if ( v19 )
  {
    v14 = (*(_DWORD *)v19)-- == 1;
    if ( v14 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v19 + 8) + 48LL))(v11, v19, v8, v19);
  }
  v15 = (unsigned int)-(v20 == 0);
  v16 = v24;
  if ( !v24 )
  {
LABEL_48:
    v17 = qword_3F30;
    if ( !(_DWORD)v15 )
      goto LABEL_25;
    goto LABEL_49;
  }
LABEL_23:
  v14 = (*v16)-- == 1;
  if ( !v14 )
    goto LABEL_48;
  (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v16 + 1) + 48LL))(v11, v15);
  v17 = qword_3F30;
  if ( !(_DWORD)v15 )
  {
LABEL_25:
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(v17 + 56))(v11, v15, v8, 1);
    return 0;
  }
LABEL_49:
  if ( (*(__int64 (**)(void))(v17 + 296))() )
    (*(void (**)(void))(qword_3F30 + 288))();
  result = *(_DWORD **)(qword_3F30 + 224);
  if ( !result )
    return 0;
  ++*result;
  return result;
}

// 0x1040
_DWORD *__fastcall sub_1040(__int64 a1, __int64 a2, _DWORD *a3, __int64 a4)
{
  __int64 v6; // rbp
  unsigned int (__fastcall *v7)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **); // rax
  __int64 v8; // rdx
  _DWORD *v9; // rdi
  __int64 v10; // rsi
  _DWORD *v11; // rbx
  int v12; // eax
  bool v13; // zf
  __int64 (__fastcall *v14)(_DWORD *, __int64, __int64, _QWORD, _QWORD, _QWORD); // r14
  __int64 v15; // rbx
  __int64 v16; // rdx
  __int64 v17; // rbp
  int v18; // ebp
  _DWORD *v19; // rcx
  _DWORD *v20; // rcx
  __int64 v21; // rax
  _DWORD *result; // rax
  __int64 v23; // rax
  __int64 v24; // rbp
  _BYTE v25[8]; // [rsp+30h] [rbp-58h] BYREF
  __int64 v26; // [rsp+38h] [rbp-50h]
  __int64 v27; // [rsp+48h] [rbp-40h]
  _DWORD *v28; // [rsp+50h] [rbp-38h] BYREF
  _DWORD *v29; // [rsp+58h] [rbp-30h]

  (*(void (__fastcall **)(__int64, _DWORD *, _QWORD, _BYTE *, __int64))(qword_3F30 + 8))(a4, a3, 0, v25, 48);
  v26 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v6 = *(_QWORD *)(a4 + 8LL * *(_QWORD *)(a4 + 16) + 16);
  v27 = v6;
  v7 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a3 )
    ++*a3;
  if ( v7(a4, a3, a3, v25, 2, &v28) )
    return 0;
  v9 = v28;
  if ( v28 )
    ++*v28;
  v10 = *(_QWORD *)(v6 + 32);
  if ( v10 )
    ++*(_DWORD *)v10;
  v11 = v29;
  if ( !v29
    || (++*v29,
        v12 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(qword_3F30 + 408))(v9, v10, v8, v11),
        v12 < 0) )
  {
    v11 = 0;
    goto LABEL_17;
  }
  if ( !v12 )
  {
    v13 = (*v11)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(*((_QWORD *)v11 + 1) + 48LL))(v9, v10, v8, v11);
    v14 = *(__int64 (__fastcall **)(_DWORD *, __int64, __int64, _QWORD, _QWORD, _QWORD))(qword_3F30 + 48);
    v15 = *(_QWORD *)(v6 + 24);
    if ( v15 )
    {
      ++*(_DWORD *)v15;
      v17 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64, _BYTE *, __int64))(qword_3F30 + 96))(
              v9,
              v10,
              v15,
              v25,
              1);
      v13 = (*(_DWORD *)v15)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(_DWORD *, __int64, __int64, __int64))(*(_QWORD *)(v15 + 8) + 48LL))(v9, v10, v16, v15);
    }
    else
    {
      v17 = 0;
    }
    v11 = 0;
    v23 = v14(v9, v10, v17, 0, 0, 0);
    if ( !v23 )
      goto LABEL_17;
    v24 = v23;
    v11 = 0;
    if ( (*(int (__fastcall **)(_DWORD *, __int64, __int64, __int64))(qword_3F30 + 408))(v9, v10, v8, v23) >= 0 )
      v11 = (_DWORD *)v24;
  }
  if ( v9 && v10 && v11 )
  {
    v18 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *, _DWORD *))(qword_3F30 + 416))(
            v9,
            v10,
            v10,
            v9,
            v11);
    v13 = (*v9)-- == 1;
    if ( !v13 )
      goto LABEL_20;
    goto LABEL_19;
  }
LABEL_17:
  v18 = -1;
  if ( v9 )
  {
    v13 = (*v9)-- == 1;
    if ( v13 )
LABEL_19:
      (*(void (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9, v10, v8, v9);
  }
LABEL_20:
  if ( v10 )
  {
    v13 = (*(_DWORD *)v10)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(_DWORD *, __int64, __int64, __int64))(*(_QWORD *)(v10 + 8) + 48LL))(v9, v10, v8, v10);
  }
  if ( v11 )
  {
    v13 = (*v11)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(*((_QWORD *)v11 + 1) + 48LL))(v9, v10, v8, v11);
  }
  v19 = v28;
  if ( v28 && (v13 = *v28 == 1, --*v28, v13) )
  {
    (*(void (**)(void))(*((_QWORD *)v19 + 1) + 48LL))();
    v20 = v29;
    if ( !v29 )
      goto LABEL_30;
  }
  else
  {
    v20 = v29;
    if ( !v29 )
      goto LABEL_30;
  }
  v13 = (*v20)-- == 1;
  if ( v13 )
  {
    (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
    v21 = qword_3F30;
    if ( v18 )
      goto LABEL_31;
    goto LABEL_36;
  }
LABEL_30:
  v21 = qword_3F30;
  if ( v18 )
  {
LABEL_31:
    (*(void (__fastcall **)(_DWORD *, __int64, __int64, __int64))(v21 + 56))(v9, v10, v8, 1);
    return 0;
  }
LABEL_36:
  if ( (*(__int64 (**)(void))(v21 + 296))() )
    (*(void (**)(void))(qword_3F30 + 288))();
  result = *(_DWORD **)(qword_3F30 + 224);
  if ( !result )
    return 0;
  ++*result;
  return result;
}

// 0x12b0
_DWORD *__fastcall sub_12B0(__int64 a1, __int64 a2, __int64 a3, __int64 a4)
{
  __int64 v4; // rsi
  __int64 v6; // rdi
  unsigned int (__fastcall *v7)(__int64, __int64, __int64, char *, __int64, _DWORD **); // rax
  _QWORD *v8; // rbp
  __int64 v9; // rdx
  __int64 v10; // rax
  __int64 v11; // rdx
  __int64 v12; // rbx
  bool v13; // zf
  __int64 v14; // rax
  _DWORD *v15; // rcx
  __int64 (__fastcall *v16)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v17; // rdi
  __int64 v18; // rdx
  __int64 v19; // rbx
  __int64 v20; // rax
  void (__fastcall *v21)(__int64, __int64, __int64, __int64, __int64, __int64); // r14
  __int64 (__fastcall *v22)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _QWORD *v23; // r13
  __int64 v24; // rsi
  __int64 v25; // rdx
  __int64 v26; // rbp
  void (__fastcall *v27)(__int64, __int64, __int64, __int64); // rax
  __int64 v28; // rax
  __int64 v29; // rax
  __int64 v30; // r12
  __int64 v31; // rcx
  _DWORD *v32; // rcx
  _QWORD *v33; // r12
  _DWORD *v34; // rcx
  __int64 (__fastcall *v35)(__int64, __int64, __int64, __int64, __int64); // r14
  __int64 (__fastcall *v36)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v37; // rdi
  __int64 v38; // rdx
  __int64 v39; // rsi
  void (__fastcall *v40)(__int64, __int64, __int64, __int64); // rax
  __int64 v41; // rdx
  __int64 v42; // rsi
  _DWORD *v43; // rbp
  __int64 v44; // rbx
  __int64 v45; // rbx
  __int64 v46; // rbp
  __int64 v47; // rax
  _DWORD *v48; // rcx
  __int64 (__fastcall *v49)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v50; // rsi
  __int64 v51; // rdx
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
  void (__fastcall *v65)(__int64, __int64, __int64, __int64); // rax
  __int64 v66; // rax
  _DWORD *v67; // rcx
  _DWORD *v68; // rax
  _DWORD *v69; // rcx
  _DWORD *v70; // rax
  _DWORD *v71; // rcx
  __int64 (__fastcall *v72)(__int64, _QWORD, __int64, char *); // rax
  _DWORD *v73; // r9
  __int64 v74; // rax
  __int64 v75; // rsi
  __int64 v76; // rax
  __int64 (__fastcall *v77)(__int64, _QWORD, __int64, __int64, __int64); // r14
  __int64 (__fastcall *v78)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v79; // rsi
  __int64 v80; // rdx
  __int64 v81; // rbx
  _DWORD *v82; // rbx
  void (__fastcall *v83)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v84; // r8
  __int64 v85; // rax
  __int64 v86; // rax
  _DWORD *v87; // rcx
  __int64 v88; // rdi
  __int64 v89; // rdx
  __int64 *v90; // rbx
  __int64 (__fastcall *v91)(__int64, _DWORD *, _DWORD *, _DWORD *, __int64); // rax
  _DWORD *v92; // rdx
  __int64 v93; // rax
  __int64 v94; // rsi
  __int64 v95; // rbx
  int v96; // r14d
  void (__fastcall *v97)(__int64, _DWORD *, __int64, __int64, _DWORD *, _DWORD *); // r13
  _DWORD *v98; // r12
  _DWORD *v99; // r14
  _DWORD *v100; // r15
  void (__fastcall *v101)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v102; // rsi
  __int64 v103; // rdx
  __int64 v104; // rbp
  void (__fastcall *v105)(void (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64); // rax
  _DWORD *v106; // r8
  _DWORD *v107; // rcx
  _DWORD *v108; // rbp
  _DWORD *v109; // rsi
  __int64 (__fastcall *v110)(__int64, __int64, __int64, __int64, __int64); // r15
  _DWORD *v111; // rbx
  __int64 v112; // rdi
  __int64 v113; // r14
  _DWORD *v114; // rsi
  __int64 v115; // rbx
  __int64 v116; // rbx
  __int64 v117; // rsi
  _DWORD *v118; // rax
  _DWORD *v119; // rcx
  __int64 (__fastcall *v120)(__int64, __int64, __int64, char *, _DWORD *); // rbx
  _DWORD *v121; // r9
  __int64 v122; // rax
  __int64 v123; // rsi
  _DWORD *v124; // rbx
  _QWORD *v125; // r15
  __int64 v126; // rsi
  __int64 v127; // rbx
  _DWORD *v128; // rcx
  __int64 (__fastcall *v129)(__int64, _DWORD *, __int64, char *); // rax
  __int64 v130; // rax
  __int64 v131; // rsi
  _DWORD *v132; // rax
  _DWORD *v133; // rcx
  __int64 (__fastcall *v134)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r14
  _DWORD *v135; // rbx
  __int64 v136; // rdi
  __int64 v137; // rsi
  __int64 (__fastcall *v138)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v139; // rbx
  __int64 v140; // rdi
  __int64 v141; // rsi
  __int64 v142; // rbx
  __int64 v143; // rdi
  void (__fastcall *v144)(__int64, __int64, __int64, __int64); // rax
  __int64 v145; // rdx
  __int64 v146; // r14
  __int64 (__fastcall *v147)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v148; // rdi
  __int64 v149; // rbx
  __int64 v150; // rsi
  __int64 v151; // rdi
  __int64 v152; // r12
  void (__fastcall *v153)(__int64, __int64, __int64, __int64, __int64); // rbx
  _DWORD *v154; // rbp
  __int64 v155; // rsi
  __int64 v156; // rax
  __int64 v157; // rax
  __int64 v158; // rbx
  void (__fastcall *v159)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v160; // rcx
  _DWORD *v161; // rbx
  _DWORD *v162; // rsi
  int v163; // ebp
  __int64 v164; // [rsp+60h] [rbp-D8h]
  __int64 v165; // [rsp+60h] [rbp-D8h]
  __int64 v166; // [rsp+68h] [rbp-D0h]
  __int64 (__fastcall *v167)(__int64, _DWORD *, __int64, _QWORD, _QWORD, __int64); // [rsp+68h] [rbp-D0h]
  __int64 (__fastcall *v168)(__int64, _QWORD, __int64, __int64, __int64); // [rsp+68h] [rbp-D0h]
  char v169[8]; // [rsp+70h] [rbp-C8h] BYREF
  __int64 v170; // [rsp+78h] [rbp-C0h]
  _QWORD *v171; // [rsp+88h] [rbp-B0h]
  _DWORD *v172; // [rsp+90h] [rbp-A8h] BYREF
  _DWORD *v173; // [rsp+98h] [rbp-A0h]
  _DWORD *v174; // [rsp+A0h] [rbp-98h]
  _DWORD *v175; // [rsp+A8h] [rbp-90h]
  _DWORD *v176; // [rsp+B0h] [rbp-88h]
  _DWORD *v177; // [rsp+B8h] [rbp-80h]
  _DWORD *v178; // [rsp+C0h] [rbp-78h]
  _DWORD *v179; // [rsp+C8h] [rbp-70h]
  _DWORD *v180; // [rsp+D0h] [rbp-68h]
  _DWORD *v181; // [rsp+D8h] [rbp-60h]
  __int64 v182; // [rsp+E0h] [rbp-58h] BYREF
  __int64 v183; // [rsp+E8h] [rbp-50h]
  _DWORD *v184; // [rsp+F0h] [rbp-48h]

  v4 = a3;
  (*(void (__fastcall **)(__int64, __int64, _QWORD, char *, __int64))(qword_3F30 + 8))(a4, a3, 0, v169, 112);
  v170 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v6 = *(_QWORD *)(a4 + 8LL * *(_QWORD *)(a4 + 16) + 16);
  v171 = (_QWORD *)v6;
  v7 = *(unsigned int (__fastcall **)(__int64, __int64, __int64, char *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( v4 )
    ++*(_DWORD *)v4;
  if ( v7(v6, v4, v4, v169, 3, &v172) )
    return 0;
  v164 = v6;
  v8 = v171;
  (*(void (__fastcall **)(__int64, __int64, _QWORD, __int64 *, __int64))(qword_3F30 + 8))(v6, v4, 0, &v182, 24);
  v182 = 0;
  v10 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD))(qword_3F30 + 344))(v6, v4, v9, 0);
  if ( !v10 )
    goto LABEL_84;
  v12 = v10;
  v6 = (__int64)v173;
  if ( !v173 )
    goto LABEL_35;
  ++*v173;
  v183 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 400))(v6, v4, v11, v6);
  v13 = (*(_DWORD *)v6)-- == 1;
  if ( !v13 )
  {
    if ( v183 )
      goto LABEL_8;
LABEL_35:
    v13 = (*(_DWORD *)v12)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v12 + 8) + 48LL))(v6, v4, v11, v12);
    v12 = 0;
    goto LABEL_38;
  }
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v4, v11, v6);
  if ( !v183 )
    goto LABEL_35;
LABEL_8:
  v14 = (*(__int64 (**)(void))(qword_3F30 + 112))();
  if ( v14 )
  {
    v166 = v12;
    do
    {
      v15 = v184;
      v184 = (_DWORD *)v14;
      if ( v15 )
      {
        v13 = (*v15)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
      }
      v16 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
      v17 = v8[3];
      if ( v17 )
      {
        ++*(_DWORD *)v17;
        v19 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
                v17,
                v4,
                v17,
                v169,
                1);
        v13 = (*(_DWORD *)v17)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17, v4, v18, v17);
      }
      else
      {
        v19 = 0;
      }
      v20 = qword_3F30;
      v21 = *(void (__fastcall **)(__int64, __int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
      v6 = v8[4];
      if ( v6 )
      {
        ++*(_DWORD *)v6;
        v20 = qword_3F30;
      }
      v22 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(v20 + 48);
      v23 = v8;
      v24 = v8[5];
      if ( v24 )
      {
        ++*(_DWORD *)v24;
        v26 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
                v6,
                v24,
                v24,
                v169,
                1);
        v13 = (*(_DWORD *)v24)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v24 + 8) + 48LL))(v6, v24, v25, v24);
      }
      else
      {
        v26 = 0;
      }
      v27 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
      if ( v184 )
        ++*v184;
      v27(v6, v24, 1, 1);
      v28 = v22(v6, v24, v26, 0, 1, 0);
      v21(v6, v24, 2, 1, v6, v28);
      v29 = v16(v6, v24, v19, 0, 1, 0);
      v12 = v166;
      if ( !v29 )
        goto LABEL_84;
      v4 = v29;
      v8 = v23;
      v6 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 336))(v6, v29, v29, v166);
      v13 = (*(_DWORD *)v4)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v4 + 8) + 48LL))(v6, v4, v11, v4);
      if ( (_DWORD)v6 == -1 )
        goto LABEL_35;
      v14 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 112))(v6, v4, v11, v183);
    }
    while ( v14 );
  }
  if ( !(*(__int64 (**)(void))(qword_3F30 + 296))() )
  {
LABEL_38:
    v30 = v164;
    v31 = v183;
    if ( !v183 )
      goto LABEL_41;
    goto LABEL_39;
  }
  v13 = (*(_DWORD *)v12)-- == 1;
  v30 = v164;
  if ( v13 )
  {
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v12 + 8) + 48LL))(v6, v4, v11, v12);
    v12 = 0;
    v31 = v183;
    if ( !v183 )
      goto LABEL_41;
  }
  else
  {
    v12 = 0;
    v31 = v183;
    if ( !v183 )
      goto LABEL_41;
  }
LABEL_39:
  v13 = (*(_DWORD *)v31)-- == 1;
  if ( v13 )
    (*(void (**)(void))(*(_QWORD *)(v31 + 8) + 48LL))();
LABEL_41:
  v32 = v184;
  if ( v184 && (v13 = *v184 == 1, --*v184, v13) )
  {
    (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
    if ( !v12 )
      goto LABEL_84;
  }
  else if ( !v12 )
  {
LABEL_84:
    v52 = 1;
    v53 = 0;
    goto LABEL_85;
  }
  v33 = (_QWORD *)(v30 + 24);
  v34 = v175;
  v175 = (_DWORD *)v12;
  if ( v34 )
  {
    v13 = (*v34)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
  }
  v35 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 32);
  v36 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v37 = v33[3];
  if ( v37 )
  {
    ++*(_DWORD *)v37;
    v39 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
            v37,
            v4,
            v37,
            v169,
            1);
    v13 = (*(_DWORD *)v37)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37, v39, v38, v37);
  }
  else
  {
    v39 = 0;
  }
  v40 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  if ( v175 )
    ++*v175;
  v40(v37, v39, 1, 1);
  v42 = v36(v37, v39, v39, 0, 1, 0);
  v43 = v172;
  if ( v172 )
    ++*v172;
  v44 = v33[4];
  if ( !v44 )
  {
    v6 = 0;
    if ( !v43 )
      goto LABEL_66;
    v13 = (*v43)-- == 1;
    if ( v13 )
    {
LABEL_60:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v43 + 1) + 48LL))(v6, v42, v41, v43);
      if ( !v44 )
      {
LABEL_66:
        v45 = v33[5];
        if ( v45 )
          goto LABEL_67;
LABEL_73:
        v46 = 0;
        if ( !v6 )
          goto LABEL_77;
        v13 = (*(_DWORD *)v6)-- == 1;
        if ( v13 )
          goto LABEL_69;
LABEL_75:
        if ( !v45 )
          goto LABEL_77;
LABEL_76:
        v13 = (*(_DWORD *)v45)-- == 1;
        if ( !v13 )
          goto LABEL_77;
LABEL_124:
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v45 + 8) + 48LL))(v6, v42, v41, v45);
        goto LABEL_77;
      }
      goto LABEL_65;
    }
LABEL_64:
    if ( !v44 )
      goto LABEL_66;
LABEL_65:
    v13 = (*(_DWORD *)v44)-- == 1;
    if ( !v13 )
      goto LABEL_66;
    goto LABEL_72;
  }
  ++*(_DWORD *)v44;
  if ( v43 )
  {
    v6 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v37, v42, v44, v43);
    v13 = (*v43)-- == 1;
    if ( v13 )
      goto LABEL_60;
    goto LABEL_64;
  }
  v6 = 0;
  v13 = (*(_DWORD *)v44)-- == 1;
  if ( !v13 )
    goto LABEL_66;
LABEL_72:
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v6, v42, v41, v44);
  v45 = v33[5];
  if ( !v45 )
    goto LABEL_73;
LABEL_67:
  ++*(_DWORD *)v45;
  if ( !v6 )
  {
    v46 = 0;
    v13 = (*(_DWORD *)v45)-- == 1;
    if ( !v13 )
      goto LABEL_77;
    goto LABEL_124;
  }
  v46 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v6, v42, v45, v6);
  v13 = (*(_DWORD *)v6)-- == 1;
  if ( !v13 )
    goto LABEL_75;
LABEL_69:
  (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v42, v41, v6);
  if ( v45 )
    goto LABEL_76;
LABEL_77:
  v47 = v35(v6, v42, v46, v42, 29);
  if ( !v47 )
    goto LABEL_84;
  v48 = v176;
  v176 = (_DWORD *)v47;
  if ( v48 )
  {
    v13 = (*v48)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
  }
  v49 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v50 = v33[6];
  if ( v50 )
  {
    ++*(_DWORD *)v50;
    v6 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
           v6,
           v50,
           v50,
           v169,
           1);
    v13 = (*(_DWORD *)v50)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v50 + 8) + 48LL))(v6, v50, v51, v50);
  }
  else
  {
    v6 = 0;
  }
  v65 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  if ( v175 )
    ++*v175;
  v52 = 1;
  v65(v6, v50, 1, 1);
  v53 = 0;
  v66 = v49(v6, 0, v6, 0, 1, 0);
  if ( !v66 )
    goto LABEL_85;
  v67 = v177;
  v177 = (_DWORD *)v66;
  if ( v67 )
  {
    v13 = (*v67)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v67 + 1) + 48LL))();
  }
  v68 = (_DWORD *)v33[1];
  if ( !v68 )
    goto LABEL_338;
  ++*v68;
  v69 = v178;
  v178 = v68;
  if ( v69 )
  {
    v13 = (*v69)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v69 + 1) + 48LL))();
  }
  v70 = (_DWORD *)v33[1];
  if ( !v70 )
    goto LABEL_338;
  ++*v70;
  v71 = v179;
  v179 = v70;
  if ( v71 )
  {
    v13 = (*v71)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v71 + 1) + 48LL))();
  }
  v72 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, char *))(qword_3F30 + 64);
  if ( v177 )
    ++*v177;
  v73 = (_DWORD *)v33[1];
  if ( v73 )
    ++*v73;
  v74 = v72(v6, 0, 4, v169);
  if ( !v74 )
    goto LABEL_338;
  v75 = v74;
  v6 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v6, v74, v11, v74);
  v13 = (*(_DWORD *)v75)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v75 + 8) + 48LL))(v6, v75, v11, v75);
  if ( (_DWORD)v6 == -1 )
  {
LABEL_338:
    v53 = 0;
    v54 = v172;
    if ( !v172 )
      goto LABEL_88;
    goto LABEL_86;
  }
  if ( !(_DWORD)v6 )
    goto LABEL_149;
  v82 = v174;
  if ( v174 )
    ++*v174;
  v6 = v33[7];
  if ( !v6 )
  {
    v53 = 0;
    if ( !v82 )
      goto LABEL_85;
    v13 = (*v82)-- == 1;
    if ( v13 )
    {
LABEL_161:
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v82 + 1) + 48LL))(v6, v53, v11, v82);
      if ( !v6 )
        goto LABEL_183;
      goto LABEL_181;
    }
    goto LABEL_177;
  }
  ++*(_DWORD *)v6;
  if ( v82 )
  {
    v53 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(
                      v6,
                      v75,
                      v6,
                      v82);
    v13 = (*v82)-- == 1;
    if ( v13 )
      goto LABEL_161;
LABEL_177:
    if ( !v6 )
      goto LABEL_183;
    goto LABEL_181;
  }
  v53 = 0;
LABEL_181:
  v13 = (*(_DWORD *)v6)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v53, v11, v6);
LABEL_183:
  if ( !v53 )
    goto LABEL_338;
  v91 = *(__int64 (__fastcall **)(__int64, _DWORD *, _DWORD *, _DWORD *, __int64))(qword_3F30 + 32);
  v92 = v177;
  if ( v177 )
    ++*v177;
  v93 = v91(v6, v53, v92, v53, 14);
  if ( !v93 )
    goto LABEL_338;
  v94 = v93;
  v6 = (__int64)v174;
  if ( v174 )
    ++*v174;
  v95 = v33[7];
  if ( !v95 )
  {
    v96 = -1;
    if ( !v6 )
      goto LABEL_230;
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
    {
LABEL_192:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v94, v11, v6);
      if ( !v95 )
        goto LABEL_230;
      goto LABEL_228;
    }
LABEL_225:
    if ( !v95 )
      goto LABEL_230;
    goto LABEL_228;
  }
  ++*(_DWORD *)v95;
  if ( v6 )
  {
    v96 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 416))(
            v6,
            v93,
            v95,
            v6,
            v93);
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
      goto LABEL_192;
    goto LABEL_225;
  }
  v96 = -1;
LABEL_228:
  v13 = (*(_DWORD *)v95)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v95 + 8) + 48LL))(v6, v94, v11, v95);
LABEL_230:
  v13 = (*(_DWORD *)v94)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v94 + 8) + 48LL))(v6, v94, v11, v94);
  if ( v96 == -1 )
    goto LABEL_338;
  v110 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 32);
  v111 = v174;
  if ( v174 )
    ++*v174;
  v112 = v33[7];
  if ( !v112 )
  {
    v113 = 0;
    if ( !v111 )
      goto LABEL_247;
    v13 = (*v111)-- == 1;
    if ( v13 )
    {
LABEL_238:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v111 + 1) + 48LL))(v112, v94, v11, v111);
      if ( !v112 )
        goto LABEL_247;
      goto LABEL_245;
    }
LABEL_242:
    if ( !v112 )
      goto LABEL_247;
    goto LABEL_245;
  }
  ++*(_DWORD *)v112;
  if ( v111 )
  {
    v113 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v112, v94, v112, v111);
    v13 = (*v111)-- == 1;
    if ( v13 )
      goto LABEL_238;
    goto LABEL_242;
  }
  v113 = 0;
LABEL_245:
  v13 = (*(_DWORD *)v112)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v112 + 8) + 48LL))(v112, v94, v11, v112);
LABEL_247:
  v114 = v172;
  if ( v172 )
    ++*v172;
  v115 = v33[4];
  if ( !v115 )
  {
    v6 = 0;
    if ( !v114 )
      goto LABEL_261;
    v13 = (*v114)-- == 1;
    if ( v13 )
    {
LABEL_252:
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v114 + 1) + 48LL))(v6, v114, v11, v114);
      if ( !v115 )
        goto LABEL_261;
      goto LABEL_259;
    }
LABEL_256:
    if ( !v115 )
      goto LABEL_261;
    goto LABEL_259;
  }
  ++*(_DWORD *)v115;
  if ( v114 )
  {
    v6 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(qword_3F30 + 384))(v112, v114, v115, v114);
    v13 = (*v114)-- == 1;
    if ( v13 )
      goto LABEL_252;
    goto LABEL_256;
  }
  v6 = 0;
LABEL_259:
  v13 = (*(_DWORD *)v115)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v115 + 8) + 48LL))(v6, v114, v11, v115);
LABEL_261:
  v116 = v33[8];
  if ( !v116 )
  {
    v117 = 0;
    if ( !v6 )
      goto LABEL_273;
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
    {
LABEL_264:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v117, v11, v6);
      if ( !v116 )
        goto LABEL_273;
      goto LABEL_271;
    }
LABEL_268:
    if ( !v116 )
      goto LABEL_273;
    goto LABEL_271;
  }
  ++*(_DWORD *)v116;
  if ( v6 )
  {
    v117 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, __int64))(qword_3F30 + 384))(v6, v114, v116, v6);
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
      goto LABEL_264;
    goto LABEL_268;
  }
  v117 = 0;
LABEL_271:
  v13 = (*(_DWORD *)v116)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v116 + 8) + 48LL))(v6, v117, v11, v116);
LABEL_273:
  v118 = (_DWORD *)v110(v6, v117, v117, v113, 36);
  if ( !v118 )
    goto LABEL_338;
  v119 = v179;
  v179 = v118;
  if ( v119 )
  {
    v13 = (*v119)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v119 + 1) + 48LL))();
    v118 = v179;
    v120 = *(__int64 (__fastcall **)(__int64, __int64, __int64, char *, _DWORD *))(qword_3F30 + 64);
    if ( !v179 )
    {
      v118 = 0;
      v121 = (_DWORD *)v33[1];
      if ( !v121 )
        goto LABEL_283;
      goto LABEL_282;
    }
  }
  else
  {
    v120 = *(__int64 (__fastcall **)(__int64, __int64, __int64, char *, _DWORD *))(qword_3F30 + 64);
  }
  ++*v118;
  v121 = (_DWORD *)v33[1];
  if ( v121 )
LABEL_282:
    ++*v121;
LABEL_283:
  v122 = v120(v6, v117, 4, v169, v118);
  if ( !v122 )
    goto LABEL_338;
  v123 = v122;
  v6 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v6, v122, v11, v122);
  v13 = (*(_DWORD *)v123)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v123 + 8) + 48LL))(v6, v123, v11, v123);
  if ( (_DWORD)v6 == -1 )
    goto LABEL_338;
  if ( !(_DWORD)v6 )
    goto LABEL_149;
  v124 = v172;
  if ( v172 )
    ++*v172;
  v125 = v33;
  v126 = v33[4];
  if ( !v126 )
  {
    v6 = 0;
    if ( !v124 )
      goto LABEL_302;
    v13 = (*v124)-- == 1;
    if ( v13 )
    {
LABEL_293:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v124 + 1) + 48LL))(v6, v126, v11, v124);
      if ( !v126 )
        goto LABEL_302;
      goto LABEL_300;
    }
LABEL_297:
    if ( !v126 )
      goto LABEL_302;
    goto LABEL_300;
  }
  ++*(_DWORD *)v126;
  if ( v124 )
  {
    v6 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v6, v126, v126, v124);
    v13 = (*v124)-- == 1;
    if ( v13 )
      goto LABEL_293;
    goto LABEL_297;
  }
  v6 = 0;
LABEL_300:
  v13 = (*(_DWORD *)v126)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v126 + 8) + 48LL))(v6, v126, v11, v126);
LABEL_302:
  v127 = v33[9];
  if ( !v127 )
  {
    v53 = 0;
    if ( !v6 )
      goto LABEL_85;
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
    {
LABEL_305:
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v53, v11, v6);
      if ( !v127 )
        goto LABEL_314;
      goto LABEL_312;
    }
LABEL_309:
    if ( !v127 )
      goto LABEL_314;
    goto LABEL_312;
  }
  ++*(_DWORD *)v127;
  if ( v6 )
  {
    v53 = (_DWORD *)(*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(
                      v6,
                      v126,
                      v127,
                      v6);
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
      goto LABEL_305;
    goto LABEL_309;
  }
  v53 = 0;
LABEL_312:
  v13 = (*(_DWORD *)v127)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v127 + 8) + 48LL))(v6, v53, v11, v127);
LABEL_314:
  if ( !v53 )
    goto LABEL_338;
  v128 = v180;
  v180 = v53;
  if ( v128 )
  {
    v13 = (*v128)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v128 + 1) + 48LL))();
  }
  v129 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, char *))(qword_3F30 + 64);
  if ( v179 )
    ++*v179;
  if ( v180 )
    ++*v180;
  v130 = v129(v6, v53, 1, v169);
  if ( !v130 )
    goto LABEL_454;
  v131 = v130;
  v6 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v6, v130, v11, v130);
  v13 = (*(_DWORD *)v131)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v131 + 8) + 48LL))(v6, v131, v11, v131);
  if ( (_DWORD)v6 == -1 )
  {
LABEL_454:
    v53 = 0;
    v52 = 1;
    v54 = v172;
    if ( !v172 )
      goto LABEL_88;
    goto LABEL_86;
  }
  if ( !(_DWORD)v6 )
  {
    v132 = v180;
    if ( !v180 )
      goto LABEL_454;
    ++*v180;
    v133 = v179;
    v179 = v132;
    if ( v133 )
    {
      v13 = (*v133)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v133 + 1) + 48LL))();
    }
    v134 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
    v135 = v172;
    if ( v172 )
      ++*v172;
    v136 = v33[4];
    if ( v136 )
    {
      ++*(_DWORD *)v136;
      if ( !v135 )
      {
        v137 = 0;
LABEL_415:
        v13 = (*(_DWORD *)v136)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v136 + 8) + 48LL))(
            v136,
            v137,
            v11,
            v136);
LABEL_417:
        v158 = v33[10];
        if ( v158 )
        {
          ++*(_DWORD *)v158;
          if ( !v137 )
          {
            v6 = 0;
LABEL_427:
            v13 = (*(_DWORD *)v158)-- == 1;
            if ( v13 )
              (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v158 + 8) + 48LL))(
                v6,
                v137,
                v11,
                v158);
LABEL_429:
            v159 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
            if ( v179 )
              ++*v179;
            v52 = 1;
            v159(v6, v137, 1, 1);
            v53 = 0;
            v157 = v134(v6, 0, v6, 0, 1, 0);
            if ( v157 )
              goto LABEL_432;
LABEL_85:
            v54 = v172;
            if ( !v172 )
              goto LABEL_88;
            goto LABEL_86;
          }
          v6 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(
                 v136,
                 v137,
                 v158,
                 v137);
          v13 = (*(_DWORD *)v137)-- == 1;
          if ( v13 )
          {
LABEL_420:
            (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v137 + 8) + 48LL))(
              v6,
              v137,
              v11,
              v137);
            if ( !v158 )
              goto LABEL_429;
            goto LABEL_427;
          }
        }
        else
        {
          v6 = 0;
          if ( !v137 )
            goto LABEL_429;
          v13 = (*(_DWORD *)v137)-- == 1;
          if ( v13 )
            goto LABEL_420;
        }
        if ( !v158 )
          goto LABEL_429;
        goto LABEL_427;
      }
      v137 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v136, v131, v136, v135);
      v13 = (*v135)-- == 1;
      if ( v13 )
      {
LABEL_336:
        (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v135 + 1) + 48LL))(
          v136,
          v137,
          v11,
          v135);
        if ( !v136 )
          goto LABEL_417;
        goto LABEL_415;
      }
    }
    else
    {
      v137 = 0;
      if ( !v135 )
        goto LABEL_417;
      v13 = (*v135)-- == 1;
      if ( v13 )
        goto LABEL_336;
    }
    if ( !v136 )
      goto LABEL_417;
    goto LABEL_415;
  }
  v168 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, __int64, __int64))(qword_3F30 + 32);
  v138 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v139 = v172;
  if ( v172 )
    ++*v172;
  v140 = v33[4];
  if ( !v140 )
  {
    v141 = 0;
    if ( !v139 )
      goto LABEL_358;
    v13 = (*v139)-- == 1;
    if ( v13 )
    {
LABEL_345:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v139 + 1) + 48LL))(
        v140,
        v141,
        v11,
        v139);
      if ( !v140 )
        goto LABEL_358;
      goto LABEL_356;
    }
LABEL_349:
    if ( !v140 )
      goto LABEL_358;
    goto LABEL_356;
  }
  ++*(_DWORD *)v140;
  if ( v139 )
  {
    v141 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v140, v131, v140, v139);
    v13 = (*v139)-- == 1;
    if ( v13 )
      goto LABEL_345;
    goto LABEL_349;
  }
  v141 = 0;
LABEL_356:
  v13 = (*(_DWORD *)v140)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v140 + 8) + 48LL))(v140, v141, v11, v140);
LABEL_358:
  v142 = v33[10];
  if ( !v142 )
  {
    v143 = 0;
    if ( !v141 )
      goto LABEL_370;
    v13 = (*(_DWORD *)v141)-- == 1;
    if ( v13 )
    {
LABEL_361:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v141 + 8) + 48LL))(v143, v141, v11, v141);
      if ( !v142 )
        goto LABEL_370;
      goto LABEL_368;
    }
LABEL_365:
    if ( !v142 )
      goto LABEL_370;
    goto LABEL_368;
  }
  ++*(_DWORD *)v142;
  if ( v141 )
  {
    v143 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v140, v141, v142, v141);
    v13 = (*(_DWORD *)v141)-- == 1;
    if ( v13 )
      goto LABEL_361;
    goto LABEL_365;
  }
  v143 = 0;
LABEL_368:
  v13 = (*(_DWORD *)v142)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v142 + 8) + 48LL))(v143, v141, v11, v142);
LABEL_370:
  v144 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  if ( v179 )
    ++*v179;
  v144(v143, v141, 1, 1);
  v146 = v138(v143, v141, v143, 0, 1, 0);
  v147 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v148 = v172;
  if ( v172 )
    ++*v172;
  v149 = v33[4];
  if ( !v149 )
  {
    v150 = 0;
    if ( !v148 )
      goto LABEL_386;
    v13 = (*v148)-- == 1;
    if ( v13 )
    {
LABEL_377:
      (*(void (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(*((_QWORD *)v148 + 1) + 48LL))(
        v148,
        v150,
        v145,
        v148);
      if ( !v149 )
        goto LABEL_386;
      goto LABEL_384;
    }
LABEL_381:
    if ( !v149 )
      goto LABEL_386;
    goto LABEL_384;
  }
  ++*(_DWORD *)v149;
  if ( v148 )
  {
    v150 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v148, v141, v149, v148);
    v13 = (*v148)-- == 1;
    if ( v13 )
      goto LABEL_377;
    goto LABEL_381;
  }
  v150 = 0;
LABEL_384:
  v13 = (*(_DWORD *)v149)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_DWORD *, __int64, __int64, __int64))(*(_QWORD *)(v149 + 8) + 48LL))(v148, v150, v145, v149);
LABEL_386:
  v151 = v33[10];
  if ( !v151 )
  {
    v152 = 0;
    if ( !v150 )
      goto LABEL_398;
    v13 = (*(_DWORD *)v150)-- == 1;
    if ( v13 )
    {
LABEL_389:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v150 + 8) + 48LL))(
        v151,
        v150,
        v145,
        v150);
      if ( !v151 )
        goto LABEL_398;
      goto LABEL_396;
    }
LABEL_393:
    if ( !v151 )
      goto LABEL_398;
    goto LABEL_396;
  }
  ++*(_DWORD *)v151;
  if ( v150 )
  {
    v152 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v151, v150, v151, v150);
    v13 = (*(_DWORD *)v150)-- == 1;
    if ( v13 )
      goto LABEL_389;
    goto LABEL_393;
  }
  v152 = 0;
LABEL_396:
  v13 = (*(_DWORD *)v151)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v151 + 8) + 48LL))(v151, v150, v145, v151);
LABEL_398:
  v153 = *(void (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v154 = v174;
  if ( v174 )
    ++*v174;
  v155 = v125[11];
  if ( !v155 )
  {
    v6 = 0;
    if ( !v154 )
      goto LABEL_412;
    v13 = (*v154)-- == 1;
    if ( v13 )
    {
LABEL_403:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v154 + 1) + 48LL))(v6, v155, v145, v154);
      if ( !v155 )
        goto LABEL_412;
      goto LABEL_410;
    }
LABEL_407:
    if ( !v155 )
      goto LABEL_412;
    goto LABEL_410;
  }
  ++*(_DWORD *)v155;
  if ( v154 )
  {
    v6 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v151, v155, v155, v154);
    v13 = (*v154)-- == 1;
    if ( v13 )
      goto LABEL_403;
    goto LABEL_407;
  }
  v6 = 0;
LABEL_410:
  v13 = (*(_DWORD *)v155)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v155 + 8) + 48LL))(v6, v155, v145, v155);
LABEL_412:
  v52 = 1;
  v153(v6, v155, 1, 1, v6);
  v53 = 0;
  v156 = v147(v6, 0, v152, 0, 1, 0);
  v157 = v168(v6, 0, v156, v146, 36);
  if ( !v157 )
    goto LABEL_85;
LABEL_432:
  v160 = v178;
  v178 = (_DWORD *)v157;
  if ( v160 )
  {
    v13 = (*v160)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v160 + 1) + 48LL))();
  }
  v161 = v174;
  if ( v174 )
    ++*v174;
  v6 = v125[11];
  if ( v6 )
    ++*(_DWORD *)v6;
  v162 = v179;
  if ( v179 && (++*v179, v161) && v6 )
  {
    v163 = (*(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, _DWORD *))(qword_3F30 + 416))(
             v6,
             v162,
             v6,
             v161,
             v162);
    v13 = (*v161)-- == 1;
    if ( v13 )
LABEL_446:
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v161 + 1) + 48LL))(v6, v162, v11, v161);
  }
  else
  {
    v163 = -1;
    if ( v161 )
    {
      v13 = (*v161)-- == 1;
      if ( v13 )
        goto LABEL_446;
    }
  }
  if ( v6 )
  {
    v13 = (*(_DWORD *)v6)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(*(_QWORD *)(v6 + 8) + 48LL))(v6, v162, v11, v6);
  }
  if ( v162 )
  {
    v13 = (*v162)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v162 + 1) + 48LL))(v6, v162, v11, v162);
  }
  v33 = v125;
  if ( v163 )
    goto LABEL_454;
LABEL_149:
  v76 = qword_3F30;
  v77 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, __int64, __int64))(qword_3F30 + 32);
  v6 = (__int64)v176;
  if ( v176 )
  {
    ++*v176;
    v76 = qword_3F30;
  }
  v78 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(v76 + 48);
  v79 = *v33;
  if ( *v33 )
  {
    ++*(_DWORD *)v79;
    v81 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
            v6,
            v79,
            v79,
            v169,
            1);
    v13 = (*(_DWORD *)v79)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v79 + 8) + 48LL))(v6, v79, v80, v79);
  }
  else
  {
    v81 = 0;
  }
  v83 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v84 = (_DWORD *)v33[1];
  if ( v84 )
    ++*v84;
  if ( v178 )
    ++*v178;
  v52 = 1;
  v83(v6, v79, 2, 1);
  v53 = 0;
  v85 = v78(v6, 0, v81, 0, 1, 0);
  v86 = v77(v6, 0, v85, v6, 7);
  if ( !v86 )
    goto LABEL_85;
  v87 = v181;
  v181 = (_DWORD *)v86;
  if ( v87 )
  {
    v13 = (*v87)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v87 + 1) + 48LL))();
  }
  v88 = v33[12];
  v167 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _QWORD, _QWORD, __int64))(qword_3F30 + 48);
  if ( v88 )
  {
    ++*(_DWORD *)v88;
    v165 = (*(__int64 (__fastcall **)(__int64, _QWORD, __int64, char *, __int64))(qword_3F30 + 96))(
             v88,
             0,
             v88,
             v169,
             1);
    v13 = (*(_DWORD *)v88)-- == 1;
    v90 = v33;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _QWORD, __int64, __int64))(*(_QWORD *)(v88 + 8) + 48LL))(v88, 0, v89, v88);
  }
  else
  {
    v90 = v33;
    v165 = 0;
  }
  v97 = *(void (__fastcall **)(__int64, _DWORD *, __int64, __int64, _DWORD *, _DWORD *))(qword_3F30 + 40);
  v98 = (_DWORD *)v90[13];
  if ( v98 )
    ++*v98;
  v99 = v176;
  if ( v176 )
    ++*v176;
  v100 = (_DWORD *)v90[14];
  if ( v100 )
    ++*v100;
  v101 = *(void (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
  v102 = *v90;
  if ( *v90 )
  {
    ++*(_DWORD *)v102;
    v104 = (*(__int64 (__fastcall **)(void (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, char *, __int64))(qword_3F30 + 96))(
             v101,
             v102,
             v102,
             v169,
             1);
    v13 = (*(_DWORD *)v102)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(void (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64))(*(_QWORD *)(v102 + 8) + 48LL))(
        v101,
        v102,
        v103,
        v102);
  }
  else
  {
    v104 = 0;
  }
  v105 = *(void (__fastcall **)(void (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD), __int64, __int64, __int64))(qword_3F30 + 40);
  v106 = (_DWORD *)v90[1];
  if ( v106 )
    ++*v106;
  if ( v178 )
    ++*v178;
  v105(v101, v102, 2, 1);
  v101(v101, v102, v104, 0, 1, 0);
  v107 = (_DWORD *)v90[15];
  if ( v107 )
    ++*v107;
  if ( v181 )
    ++*v181;
  v108 = (_DWORD *)v90[16];
  if ( v108 )
    ++*v108;
  v6 = (__int64)v179;
  if ( v179 )
    ++*v179;
  v109 = (_DWORD *)v90[17];
  if ( v109 )
    ++*v109;
  if ( v177 )
    ++*v177;
  v97(v6, v109, 5, 3, v98, v99);
  v53 = (_DWORD *)v167(v6, v109, v165, 0, 0, 1);
  v52 = 2 - (v53 == 0);
  v54 = v172;
  if ( v172 )
  {
LABEL_86:
    v13 = (*v54)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v54 + 1) + 48LL))(v6, v53);
  }
LABEL_88:
  v55 = v173;
  if ( v173 )
  {
    v13 = (*v173)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v55 + 1) + 48LL))(v6, v53);
  }
  v56 = v174;
  if ( v174 )
  {
    v13 = (*v174)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v56 + 1) + 48LL))(v6, v53);
  }
  v57 = v175;
  if ( v175 )
  {
    v13 = (*v175)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v57 + 1) + 48LL))(v6, v53);
  }
  v58 = v176;
  if ( v176 )
  {
    v13 = (*v176)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v58 + 1) + 48LL))(v6, v53);
  }
  v59 = v177;
  if ( v177 )
  {
    v13 = (*v177)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v59 + 1) + 48LL))(v6, v53);
  }
  v60 = v178;
  if ( v178 )
  {
    v13 = (*v178)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v60 + 1) + 48LL))(v6, v53);
  }
  v61 = v179;
  if ( v179 )
  {
    v13 = (*v179)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v61 + 1) + 48LL))(v6, v53);
  }
  v62 = v180;
  if ( v180 && (v13 = *v180 == 1, --*v180, v13) )
  {
    (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v62 + 1) + 48LL))(v6, v53);
    v63 = v181;
    if ( !v181 )
      goto LABEL_113;
  }
  else
  {
    v63 = v181;
    if ( !v181 )
      goto LABEL_113;
  }
  v13 = (*v63)-- == 1;
  if ( v13 )
  {
    (*(void (__fastcall **)(__int64, _DWORD *))(*((_QWORD *)v63 + 1) + 48LL))(v6, v53);
    if ( v52 == 1 )
      goto LABEL_114;
    goto LABEL_120;
  }
LABEL_113:
  if ( v52 == 1 )
  {
LABEL_114:
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(qword_3F30 + 56))(v6, v53, v11, 1);
    return 0;
  }
LABEL_120:
  if ( v53 )
    return v53;
  v53 = *(_DWORD **)(qword_3F30 + 224);
  if ( v53 )
  {
    ++*v53;
    return v53;
  }
  return 0;
}

// 0x28d0
__int64 __fastcall sub_28D0(__int64 a1, __int64 a2, _DWORD *a3, __int64 a4)
{
  __int64 v5; // rdi
  _QWORD *v6; // rbx
  unsigned int (__fastcall *v7)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v8)(__int64, _DWORD *, __int64, _BYTE *); // rax
  _DWORD *v9; // r9
  __int64 v10; // rax
  __int64 v11; // rdx
  int v12; // ebp
  __int64 v13; // rsi
  bool v14; // zf
  __int64 (__fastcall *v15)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v16; // rsi
  __int64 v17; // rsi
  __int64 v18; // r14
  _DWORD *v19; // rcx
  _DWORD *v20; // rcx
  _DWORD *v21; // r8
  _DWORD *v22; // rcx
  __int64 (__fastcall *v23)(__int64, __int64, __int64, _BYTE *); // rbp
  void (__fastcall *v24)(__int64, __int64, __int64, __int64); // rax
  __int64 v25; // rax
  _DWORD *v26; // r9
  __int64 v27; // rax
  __int64 v28; // rdx
  __int64 v29; // rsi
  __int64 (__fastcall *v30)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v31; // rdx
  __int64 v32; // rsi
  void (__fastcall *v33)(__int64, __int64, __int64, __int64); // rax
  __int64 v34; // rax
  __int64 (__fastcall *v35)(__int64, __int64, __int64, _BYTE *, __int64, __int64); // r15
  __int64 (__fastcall *v36)(__int64, __int64, __int64, __int64, __int64, __int64); // r12
  __int64 v37; // rdi
  __int64 v38; // rdx
  __int64 v39; // r14
  __int64 v40; // rbx
  __int64 v41; // rdx
  __int64 v42; // rax
  __int64 v43; // rax
  __int64 v44; // rdx
  _DWORD *v45; // rcx
  _DWORD *v46; // rcx
  _DWORD *v47; // rcx
  _DWORD *v48; // rcx
  _DWORD *v49; // rcx
  _DWORD *v51; // [rsp+38h] [rbp-90h] BYREF
  _BYTE v52[8]; // [rsp+40h] [rbp-88h] BYREF
  __int64 v53; // [rsp+48h] [rbp-80h]
  _QWORD *v54; // [rsp+58h] [rbp-70h]
  _DWORD *v55; // [rsp+60h] [rbp-68h] BYREF
  _DWORD *v56; // [rsp+68h] [rbp-60h]
  _DWORD *v57; // [rsp+70h] [rbp-58h]
  _DWORD *v58; // [rsp+78h] [rbp-50h]
  _DWORD *v59; // [rsp+80h] [rbp-48h] BYREF
  _DWORD *v60; // [rsp+88h] [rbp-40h] BYREF

  v5 = a4;
  (*(void (__fastcall **)(__int64, _DWORD *, _QWORD, _BYTE *, __int64))(qword_3F30 + 8))(a4, a3, 0, v52, 64);
  v53 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v6 = *(_QWORD **)(v5 + 8LL * *(_QWORD *)(v5 + 16) + 16);
  v54 = v6;
  v7 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, _BYTE *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a3 )
    ++*a3;
  if ( v7(v5, a3, a3, v52, 3, &v55) )
    return 0;
  v8 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _BYTE *))(qword_3F30 + 64);
  if ( v55 )
    ++*v55;
  v9 = (_DWORD *)v6[3];
  if ( v9 )
    ++*v9;
  v10 = v8(v5, a3, 9, v52);
  v12 = 1;
  if ( v10 )
  {
    v13 = v10;
    v5 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v5, v10, v11, v10);
    v14 = (*(_DWORD *)v13)-- == 1;
    if ( v14 )
    {
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v13 + 8) + 48LL))(v5, v13, v11, v13);
      if ( (_DWORD)v5 != -1 )
      {
LABEL_11:
        if ( (_DWORD)v5 )
        {
          v21 = v55;
          if ( !v55 )
          {
            v12 = 1;
            v13 = 0;
            v20 = v56;
            if ( !v56 )
              goto LABEL_94;
            goto LABEL_92;
          }
          ++*v55;
          v22 = v58;
          v58 = v21;
          if ( v22 )
            goto LABEL_42;
          goto LABEL_27;
        }
        v15 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
        v16 = v6[4];
        if ( v16 )
        {
          ++*(_DWORD *)v16;
          v5 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *, __int64))(qword_3F30 + 96))(
                 v5,
                 v16,
                 v16,
                 v52,
                 1);
          v14 = (*(_DWORD *)v16)-- == 1;
          if ( v14 )
          {
            (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v16 + 8) + 48LL))(
              v5,
              v16,
              v11,
              v16);
            v17 = v6[5];
            if ( !v17 )
              goto LABEL_15;
            goto LABEL_30;
          }
        }
        else
        {
          v5 = 0;
        }
        v17 = v6[5];
        if ( !v17 )
        {
LABEL_15:
          v18 = 0;
          if ( !v5 )
            goto LABEL_38;
          v14 = (*(_DWORD *)v5)-- == 1;
          if ( !v14 )
          {
LABEL_17:
            if ( !v17 )
              goto LABEL_38;
LABEL_18:
            v14 = (*(_DWORD *)v17)-- == 1;
            if ( !v14 )
              goto LABEL_38;
LABEL_37:
            (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v17 + 8) + 48LL))(
              v5,
              v17,
              v11,
              v17);
            goto LABEL_38;
          }
LABEL_32:
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(v5, v17, v11, v5);
          if ( !v17 )
          {
LABEL_38:
            v24 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
            if ( v56 )
              ++*v56;
            v12 = 1;
            v24(v5, v17, 1, 1);
            v13 = 0;
            v25 = v15(v5, 0, v18, 0, 1, 0);
            v21 = (_DWORD *)v25;
            if ( !v25 )
              goto LABEL_90;
            v22 = v58;
            v58 = (_DWORD *)v25;
            if ( v22 )
            {
LABEL_42:
              v14 = (*v22)-- == 1;
              if ( v14 )
                (*(void (**)(void))(*((_QWORD *)v22 + 1) + 48LL))();
              v21 = v58;
              v23 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *))(qword_3F30 + 64);
              if ( !v58 )
              {
                v26 = (_DWORD *)v6[3];
                if ( !v26 )
                {
LABEL_47:
                  v27 = v23(v5, v13, 9, v52);
                  if ( !v27 )
                    goto LABEL_54;
                  v29 = v27;
                  v5 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(
                         v5,
                         v27,
                         v28,
                         v27);
                  v14 = (*(_DWORD *)v29)-- == 1;
                  if ( v14 )
                    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v29 + 8) + 48LL))(
                      v5,
                      v29,
                      v11,
                      v29);
                  if ( (_DWORD)v5 == -1 )
                  {
LABEL_54:
                    v13 = 0;
                    goto LABEL_64;
                  }
                  if ( !(_DWORD)v5 )
                  {
                    v13 = (__int64)v57;
                    if ( v57 )
                    {
                      ++*v57;
                      v12 = 2;
                      goto LABEL_90;
                    }
                    goto LABEL_54;
                  }
                  v30 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
                  v5 = v6[6];
                  if ( v5 )
                  {
                    ++*(_DWORD *)v5;
                    v32 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *, __int64))(qword_3F30 + 96))(
                            v5,
                            v29,
                            v5,
                            v52,
                            1);
                    v14 = (*(_DWORD *)v5)-- == 1;
                    if ( v14 )
                      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(
                        v5,
                        v32,
                        v31,
                        v5);
                  }
                  else
                  {
                    v32 = 0;
                  }
                  v33 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
                  if ( v58 )
                    ++*v58;
                  v33(v5, v32, 1, 1);
                  v13 = v30(v5, v32, v32, 0, 1, 0);
                  v12 = 2;
                  if ( !v13 )
                  {
LABEL_64:
                    (*(void (__fastcall **)(__int64, __int64, _DWORD **, _DWORD **, _DWORD **))(qword_3F30 + 80))(
                      v5,
                      v13,
                      &v60,
                      &v51,
                      &v59);
                    v34 = qword_3F30;
                    v35 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *, __int64, __int64))(qword_3F30 + 64);
                    v13 = (__int64)v51;
                    if ( v51 )
                    {
                      ++*v51;
                      v34 = qword_3F30;
                    }
                    v36 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64, __int64))(v34 + 40);
                    v37 = v6[7];
                    if ( v37 )
                    {
                      ++*(_DWORD *)v37;
                      v39 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *, __int64))(qword_3F30 + 96))(
                              v37,
                              v13,
                              v37,
                              v52,
                              1);
                      v14 = (*(_DWORD *)v37)-- == 1;
                      if ( v14 )
                      {
                        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v37 + 8) + 48LL))(
                          v37,
                          v13,
                          v38,
                          v37);
                        v5 = v6[8];
                        if ( !v5 )
                        {
LABEL_69:
                          v40 = 0;
                          goto LABEL_74;
                        }
LABEL_72:
                        ++*(_DWORD *)v5;
                        v40 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *, __int64))(qword_3F30 + 96))(
                                v5,
                                v13,
                                v5,
                                v52,
                                1);
                        v14 = (*(_DWORD *)v5)-- == 1;
                        if ( v14 )
                          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v5 + 8) + 48LL))(
                            v5,
                            v13,
                            v41,
                            v5);
LABEL_74:
                        v12 = 1;
                        v42 = v36(v5, v13, 2, 1, v39, v40);
                        v43 = v35(v5, v13, 10, v52, v13, v42);
                        if ( !v43 )
                          goto LABEL_89;
                        v13 = v43;
                        v5 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(
                               v5,
                               v43,
                               v44,
                               v43);
                        v14 = (*(_DWORD *)v13)-- == 1;
                        if ( v14 )
                          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v13 + 8) + 48LL))(
                            v5,
                            v13,
                            v11,
                            v13);
                        if ( (_DWORD)v5 == 1 && (v13 = (__int64)v57) != 0 )
                        {
                          ++*v57;
                          v45 = v51;
                          if ( v51 )
                          {
                            v14 = (*v51)-- == 1;
                            if ( v14 )
                              (*(void (**)(void))(*((_QWORD *)v45 + 1) + 48LL))();
                          }
                          v46 = v60;
                          if ( v60 )
                          {
                            v14 = (*v60)-- == 1;
                            if ( v14 )
                              (*(void (**)(void))(*((_QWORD *)v46 + 1) + 48LL))();
                          }
                          v47 = v59;
                          v12 = 2;
                          if ( v59 )
                          {
                            v14 = (*v59)-- == 1;
                            if ( v14 )
                            {
                              (*(void (**)(void))(*((_QWORD *)v47 + 1) + 48LL))();
                              v19 = v55;
                              if ( !v55 )
                              {
LABEL_91:
                                v20 = v56;
                                if ( !v56 )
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
                          (*(void (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *))(qword_3F30 + 136))(
                            v5,
                            v13,
                            v60,
                            v51,
                            v59);
                          v13 = 0;
                        }
                        goto LABEL_90;
                      }
                    }
                    else
                    {
                      v39 = 0;
                    }
                    v5 = v6[8];
                    if ( !v5 )
                      goto LABEL_69;
                    goto LABEL_72;
                  }
LABEL_90:
                  v19 = v55;
                  if ( !v55 )
                    goto LABEL_91;
                  goto LABEL_22;
                }
LABEL_46:
                ++*v26;
                goto LABEL_47;
              }
LABEL_45:
              ++*v21;
              v26 = (_DWORD *)v6[3];
              if ( !v26 )
                goto LABEL_47;
              goto LABEL_46;
            }
LABEL_27:
            v23 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _BYTE *))(qword_3F30 + 64);
            goto LABEL_45;
          }
          goto LABEL_18;
        }
LABEL_30:
        ++*(_DWORD *)v17;
        if ( !v5 )
        {
          v18 = 0;
          v14 = (*(_DWORD *)v17)-- == 1;
          if ( !v14 )
            goto LABEL_38;
          goto LABEL_37;
        }
        v18 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v5, v17, v17, v5);
        v14 = (*(_DWORD *)v5)-- == 1;
        if ( !v14 )
          goto LABEL_17;
        goto LABEL_32;
      }
    }
    else if ( (_DWORD)v5 != -1 )
    {
      goto LABEL_11;
    }
  }
  v13 = 0;
  v19 = v55;
  if ( !v55 )
    goto LABEL_91;
LABEL_22:
  v14 = (*v19)-- == 1;
  if ( !v14 )
    goto LABEL_91;
  (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v19 + 1) + 48LL))(v5, v13);
  v20 = v56;
  if ( !v56 )
    goto LABEL_94;
LABEL_92:
  v14 = (*v20)-- == 1;
  if ( v14 )
    (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v20 + 1) + 48LL))(v5, v13);
LABEL_94:
  v48 = v57;
  if ( v57 && (v14 = *v57 == 1, --*v57, v14) )
  {
    (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
    v49 = v58;
    if ( !v58 )
      goto LABEL_98;
  }
  else
  {
    v49 = v58;
    if ( !v58 )
      goto LABEL_98;
  }
  v14 = (*v49)-- == 1;
  if ( v14 )
  {
    (*(void (**)(void))(*((_QWORD *)v49 + 1) + 48LL))();
    if ( v12 == 1 )
      goto LABEL_99;
    goto LABEL_105;
  }
LABEL_98:
  if ( v12 == 1 )
  {
LABEL_99:
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 56))(v5, v13, v11, 1);
    return 0;
  }
LABEL_105:
  if ( v13 )
    return v13;
  v13 = *(_QWORD *)(qword_3F30 + 224);
  if ( v13 )
  {
    ++*(_DWORD *)v13;
    return v13;
  }
  return 0;
}

// 0x2f50
__int64 __fastcall sub_2F50(
        double a1,
        double a2,
        double a3,
        double a4,
        double a5,
        double a6,
        __m128 a7,
        __int64 a8,
        __int64 a9,
        _DWORD *a10,
        __int64 a11,
        __int64 a12,
        __int64 a13,
        int a14,
        int a15,
        int a16,
        int a17,
        int a18,
        int a19,
        int a20,
        int a21,
        int a22,
        int a23,
        int a24,
        int a25,
        int a26,
        int a27,
        int a28,
        int a29,
        int a30,
        int a31,
        __int64 a32,
        __int64 a33,
        __int64 a34,
        __int64 a35,
        __int64 a36,
        __int64 a37,
        int a38,
        int a39,
        int a40,
        int a41,
        int a42,
        __int128 a43)
{
  __int64 v44; // rdi
  _QWORD *v45; // r13
  unsigned int (__fastcall *v46)(__int64, _DWORD *, _DWORD *, char *, __int64, _DWORD **); // rax
  __int64 v47; // rdx
  int v48; // r8d
  int v49; // r9d
  _DWORD *v50; // rsi
  bool v51; // zf
  __int64 v52; // rsi
  __int64 v53; // rsi
  _DWORD *v54; // rcx
  _DWORD *v55; // rcx
  __int64 v56; // rax
  _DWORD *v57; // rcx
  __int64 (__fastcall *v58)(__int64, _QWORD, __int64, _QWORD, __int64, __int64); // r14
  __int64 v59; // rsi
  __int64 v60; // r15
  _DWORD *v61; // rcx
  __int64 (__fastcall *v62)(__int64, __int64, __int64, __int64, __int64); // r12
  _DWORD *v63; // rbp
  __int64 v64; // rbx
  __int64 v65; // rsi
  void (__fastcall *v66)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v67; // r8
  __int64 v68; // rax
  __int64 v69; // rsi
  void (__fastcall *v70)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v71; // r8
  _DWORD *v72; // r9
  __int64 v73; // rax
  __int64 v74; // rax
  double v75; // xmm4_8
  double v76; // xmm5_8
  __int64 v77; // rsi
  _BOOL4 v78; // r14d
  __int64 v79; // rax
  _DWORD *v80; // rcx
  _DWORD *v81; // rbp
  _DWORD *v82; // rcx
  __int64 (__fastcall *v83)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD); // r15
  char v84; // al
  __int64 v85; // rbx
  __int64 v86; // rax
  _DWORD *v87; // rcx
  int v88; // ebx
  int v89; // ebx
  __int64 (__fastcall *v90)(__int64, __int64, __int64, char *); // rax
  _DWORD *v91; // r8
  __int64 v92; // rax
  __int64 v93; // rdx
  __int64 v94; // rdx
  int v95; // ebx
  _DWORD *v96; // rax
  _DWORD *v97; // rcx
  __int64 (__fastcall *v98)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v99; // rbx
  __int64 v100; // rdx
  unsigned int (__fastcall *v101)(__int64, __int64, __int64, char *, __int64, _DWORD **); // r15
  __int64 v102; // rbp
  __int64 v103; // rbx
  void (__fastcall *v104)(__int64, __int64, __int64, __int64); // rax
  __int64 v105; // rax
  _DWORD *v106; // rcx
  void (__fastcall *v107)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v108; // r8
  _DWORD *v109; // r9
  __int64 v110; // rax
  __int64 v111; // rdx
  _DWORD *v112; // rcx
  _DWORD *v113; // rcx
  __int64 v114; // rdi
  __int64 (__fastcall *v115)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD); // r15
  __int64 v116; // rbp
  __int64 v117; // rbx
  __int64 v118; // rax
  __int64 v119; // rax
  __int64 v120; // rdx
  _DWORD *v121; // rcx
  __int64 v122; // rdi
  __int64 (__fastcall *v123)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD); // r15
  __int64 v124; // rbp
  __int64 v125; // rbx
  __int64 v126; // rax
  __int64 (__fastcall *v127)(__int64, __int64, __int64, char *, __int64, __int64); // r15
  __int64 v128; // rbp
  __int64 v129; // rdx
  __int64 v130; // rbx
  __int64 v131; // rax
  __int64 v132; // rdx
  int v133; // ebx
  _DWORD *v134; // rcx
  _DWORD *v135; // rcx
  _DWORD *v136; // rcx
  __int64 (__fastcall *v137)(__int64, __int64, __int64, char *); // rax
  _DWORD *v138; // r9
  __int64 v139; // rax
  int v140; // ebx
  _DWORD *v141; // rbp
  _DWORD *v142; // rbx
  __int64 (__fastcall *v143)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v144; // rdi
  __int64 v145; // rdx
  void (__fastcall *v146)(__int64, __int64, __int64, __int64); // rax
  _DWORD *v147; // r8
  __int64 v148; // rax
  int v149; // r15d
  __int64 (__fastcall *v151)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 (__fastcall *v152)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 (__fastcall *v153)(__int64, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+38h] [rbp-110h]
  __int64 v154; // [rsp+38h] [rbp-110h]
  unsigned int v155; // [rsp+44h] [rbp-104h]
  __int64 v156; // [rsp+48h] [rbp-100h]
  void (__fastcall *v157)(__int64, __int64, __int64, __int64, __int64); // [rsp+48h] [rbp-100h]
  void (__fastcall *v158)(__int64, __int64, __int64, __int64, __int64); // [rsp+50h] [rbp-F8h]
  __int64 v159; // [rsp+50h] [rbp-F8h]
  _DWORD *v160; // [rsp+58h] [rbp-F0h] BYREF
  char v161[8]; // [rsp+60h] [rbp-E8h] BYREF
  __int64 v162; // [rsp+68h] [rbp-E0h]
  _QWORD *v163; // [rsp+78h] [rbp-D0h]
  _DWORD *v164; // [rsp+80h] [rbp-C8h] BYREF
  _DWORD *v165; // [rsp+88h] [rbp-C0h]
  _DWORD *v166; // [rsp+90h] [rbp-B8h]
  _DWORD *v167; // [rsp+98h] [rbp-B0h]
  _DWORD *v168; // [rsp+A0h] [rbp-A8h]
  _DWORD *v169; // [rsp+A8h] [rbp-A0h]
  _DWORD *v170; // [rsp+B0h] [rbp-98h]
  _DWORD *v171; // [rsp+B8h] [rbp-90h]
  _DWORD *v172; // [rsp+C0h] [rbp-88h]
  _DWORD *v173; // [rsp+D0h] [rbp-78h] BYREF
  _DWORD *v174; // [rsp+D8h] [rbp-70h]
  _DWORD *v175; // [rsp+E0h] [rbp-68h] BYREF
  _DWORD *v176; // [rsp+E8h] [rbp-60h] BYREF
  __m128 v177; // [rsp+F0h] [rbp-58h]

  v177 = a7;
  v44 = a11;
  (*(void (__fastcall **)(__int64, _DWORD *, _QWORD, char *, __int64))(qword_3F30 + 8))(a11, a10, 0, v161, 104);
  v162 = (*(__int64 (**)(void))(qword_3F30 + 312))();
  v45 = *(_QWORD **)(v44 + 8LL * *(_QWORD *)(v44 + 16) + 16);
  v163 = v45;
  v46 = *(unsigned int (__fastcall **)(__int64, _DWORD *, _DWORD *, char *, __int64, _DWORD **))(qword_3F30 + 152);
  if ( a10 )
    ++*a10;
  if ( v46(v44, a10, a10, v161, 1, &v164) )
    JUMPOUT(0x3E8C);
  v50 = v164;
  if ( !v164 )
  {
    v53 = 0;
    v54 = v165;
    if ( !v165 )
      goto LABEL_258;
    goto LABEL_11;
  }
  ++*v164;
  v44 = (*(unsigned int (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(qword_3F30 + 408))(v44, v50, v47, v50);
  v51 = (*v50)-- == 1;
  if ( v51 )
  {
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *))(*((_QWORD *)v50 + 1) + 48LL))(v44, v50, v47, v50);
    v51 = (_DWORD)v44 == 0;
    if ( (int)v44 < 0 )
      goto LABEL_250;
  }
  else
  {
    v51 = (_DWORD)v44 == 0;
    if ( (int)v44 < 0 )
      goto LABEL_250;
  }
  if ( v51 )
  {
    v52 = *(_QWORD *)(qword_3F30 + 232);
    if ( !v52 )
      goto LABEL_250;
  }
  else
  {
    v52 = *(_QWORD *)(qword_3F30 + 240);
    if ( !v52 )
      goto LABEL_250;
  }
  ++*(_DWORD *)v52;
  v44 = (*(unsigned int (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v44, v52, v47, v52);
  v51 = (*(_DWORD *)v52)-- == 1;
  if ( v51 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v52 + 8) + 48LL))(v44, v52, v47, v52);
  if ( (_DWORD)v44 == -1 )
  {
LABEL_250:
    v53 = 0;
    v61 = v164;
    if ( !v164 )
      goto LABEL_257;
    goto LABEL_251;
  }
  if ( (_DWORD)v44 )
  {
    v53 = (*(__int64 (__fastcall **)(__int64, __int64, _QWORD, __int64))(qword_3F30 + 40))(v44, v52, 0, 3);
    v61 = v164;
    if ( !v164 )
      goto LABEL_257;
LABEL_251:
    v51 = (*v61)-- == 1;
    if ( !v51 )
      goto LABEL_257;
    (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v61 + 1) + 48LL))(v44, v53);
    v54 = v165;
    if ( v165 )
      goto LABEL_11;
LABEL_258:
    v55 = v166;
    if ( !v166 )
      goto LABEL_264;
    goto LABEL_259;
  }
  v53 = 0;
  v56 = (*(__int64 (__fastcall **)(__int64, _QWORD, _QWORD, __int64))(qword_3F30 + 40))(v44, 0, 0, 3);
  if ( !v56 )
    goto LABEL_256;
  v57 = v165;
  v165 = (_DWORD *)v56;
  if ( v57 )
  {
    v51 = (*v57)-- == 1;
    if ( v51 )
      (*(void (**)(void))(*((_QWORD *)v57 + 1) + 48LL))();
  }
  v58 = *(__int64 (__fastcall **)(__int64, _QWORD, __int64, _QWORD, __int64, __int64))(qword_3F30 + 48);
  v59 = v45[3];
  if ( v59 )
  {
    ++*(_DWORD *)v59;
    v60 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
            v44,
            v59,
            v59,
            v161,
            1);
    v51 = (*(_DWORD *)v59)-- == 1;
    if ( v51 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v59 + 8) + 48LL))(v44, v59, v47, v59);
  }
  else
  {
    v60 = 0;
  }
  v62 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v44 = *(_QWORD *)(qword_3F30 + 48);
  v63 = v164;
  if ( v164 )
    ++*v164;
  v64 = v45[4];
  if ( v64 )
  {
    ++*(_DWORD *)v64;
    if ( !v63 )
    {
      v65 = 0;
      goto LABEL_43;
    }
    v65 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v44, v59, v64, v63);
    v51 = (*v63)-- == 1;
    if ( v51 )
      goto LABEL_36;
    goto LABEL_40;
  }
  v65 = 0;
  if ( v63 )
  {
    v51 = (*v63)-- == 1;
    if ( v51 )
    {
LABEL_36:
      (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v63 + 1) + 48LL))(v44, v65, v47, v63);
      if ( !v64 )
        goto LABEL_45;
LABEL_43:
      v51 = (*(_DWORD *)v64)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v64 + 8) + 48LL))(v44, v65, v47, v64);
      goto LABEL_45;
    }
LABEL_40:
    if ( !v64 )
      goto LABEL_45;
    goto LABEL_43;
  }
LABEL_45:
  v66 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v67 = (_DWORD *)v45[5];
  if ( v67 )
    ++*v67;
  v66(v44, v65, 1, 1);
  v68 = ((__int64 (__fastcall *)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))v44)(v44, v65, v65, 0, 1, 0);
  v69 = v62(v44, v65, 1, 1, v68);
  v70 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
  v71 = (_DWORD *)v45[6];
  if ( v71 )
    ++*v71;
  v72 = (_DWORD *)v45[7];
  if ( v72 )
    ++*v72;
  v70(v44, v69, 1, 3);
  v53 = 0;
  v73 = v58(v44, 0, v60, 0, 1, 1);
  if ( !v73 )
    goto LABEL_256;
  v44 = v73;
  v74 = (*(__int64 (__fastcall **)(__int64, _QWORD, __int64, __int64))(qword_3F30 + 400))(v73, 0, v47, v73);
  if ( !v74 )
    goto LABEL_250;
  v77 = v74;
  v51 = (*(_DWORD *)v44)-- == 1;
  if ( v51 )
    (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v74, v47, v44);
  v155 = 1;
  v78 = 1;
  while ( 1 )
  {
    while ( 1 )
    {
      do
      {
        v79 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, double, double, double, double, double, double, double))(qword_3F30 + 112))(
                v44,
                v77,
                v47,
                v77,
                a1,
                a2,
                a3,
                a4,
                v75,
                v76,
                0.0);
        if ( !v79 )
        {
          v78 = (*(__int64 (**)(void))(qword_3F30 + 296))() != 0;
LABEL_247:
          v51 = (*(_DWORD *)v77)-- == 1;
          if ( !v51 )
            goto LABEL_249;
LABEL_248:
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v77 + 8) + 48LL))(v44, v77, v47, v77);
          goto LABEL_249;
        }
        if ( (*(unsigned int (__fastcall **)(__int64, __int64, __int64, char *, __int64, _DWORD **))(qword_3F30 + 152))(
               v44,
               v77,
               v79,
               v161,
               2,
               &v173) == -1
          || !v173 )
        {
          goto LABEL_247;
        }
        v80 = v166;
        v166 = v173;
        if ( v80 )
        {
          v51 = (*v80)-- == 1;
          if ( v51 )
            (*(void (**)(void))(*((_QWORD *)v80 + 1) + 48LL))();
        }
        v81 = v174;
        if ( !v174 )
          goto LABEL_247;
        v82 = v167;
        v167 = v174;
        if ( !v82 )
        {
          v83 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD))(qword_3F30 + 48);
LABEL_70:
          ++*v81;
          v84 = 0;
          v85 = v45[8];
          if ( !v85 )
            goto LABEL_74;
          goto LABEL_71;
        }
        v51 = (*v82)-- == 1;
        if ( v51 )
          (*(void (**)(void))(*((_QWORD *)v82 + 1) + 48LL))();
        v81 = v167;
        v83 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD))(qword_3F30 + 48);
        if ( v167 )
          goto LABEL_70;
        v84 = 1;
        v81 = 0;
        v85 = v45[8];
        if ( !v85 )
          goto LABEL_74;
LABEL_71:
        ++*(_DWORD *)v85;
        if ( v81 )
        {
          v44 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *))(qword_3F30 + 384))(v44, v77, v85, v81);
          v51 = (*v81)-- == 1;
          if ( !v51 )
            goto LABEL_77;
          goto LABEL_76;
        }
LABEL_74:
        v44 = 0;
        if ( v84 )
          goto LABEL_77;
        v51 = (*v81)-- == 1;
        if ( !v51 )
          goto LABEL_77;
LABEL_76:
        (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v81 + 1) + 48LL))(v44, v77, v47, v81);
LABEL_77:
        if ( v85 )
        {
          v51 = (*(_DWORD *)v85)-- == 1;
          if ( v51 )
            (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v85 + 8) + 48LL))(
              v44,
              v77,
              v47,
              v85);
        }
        v86 = v83(v44, v77, v44, 0, 0, 0);
        if ( v86 )
        {
          v44 = v86;
          v87 = v168;
          v168 = (_DWORD *)v86;
          if ( !v87 )
            goto LABEL_85;
          v51 = (*v87)-- == 1;
          if ( v51 )
            (*(void (__fastcall **)(__int64))(*((_QWORD *)v87 + 1) + 48LL))(v86);
          v44 = (__int64)v168;
          if ( v168 )
          {
LABEL_85:
            ++*(_DWORD *)v44;
            v88 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v44, v77, v47, v44);
            v51 = (*(_DWORD *)v44)-- == 1;
            if ( v51 )
              (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(
                v44,
                v77,
                v47,
                v44);
            if ( v88 >= 0 )
            {
              if ( v88 )
              {
                v44 = *(_QWORD *)(qword_3F30 + 240);
                if ( !v44 )
                  goto LABEL_247;
              }
              else
              {
                v44 = *(_QWORD *)(qword_3F30 + 232);
                if ( !v44 )
                  goto LABEL_247;
              }
              ++*(_DWORD *)v44;
              v89 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(
                      v44,
                      v77,
                      v47,
                      v44);
              v51 = (*(_DWORD *)v44)-- == 1;
              if ( v51 )
                (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(
                  v44,
                  v77,
                  v47,
                  v44);
              if ( v89 != -1 )
                continue;
            }
          }
        }
        goto LABEL_247;
      }
      while ( v89 );
      v90 = *(__int64 (__fastcall **)(__int64, __int64, __int64, char *))(qword_3F30 + 64);
      v91 = (_DWORD *)v45[9];
      if ( v91 )
        ++*v91;
      if ( v168 )
        ++*v168;
      v92 = v90(v44, v77, 6, v161);
      if ( !v92 )
        goto LABEL_189;
      v44 = v92;
      v95 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v92, v77, v93, v92);
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v94, v44);
      if ( v95 == -1 )
        goto LABEL_189;
      if ( v95 )
        break;
      v96 = v166;
      if ( !v166 )
        goto LABEL_189;
      ++*v166;
      v97 = v171;
      v171 = v96;
      if ( v97 )
      {
        v51 = (*v97)-- == 1;
        if ( v51 )
          (*(void (**)(void))(*((_QWORD *)v97 + 1) + 48LL))();
      }
      v98 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
      v99 = v45[10];
      if ( v99 )
      {
        ++*(_DWORD *)v99;
        v44 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
                v44,
                v77,
                v99,
                v161,
                1);
        v51 = (*(_DWORD *)v99)-- == 1;
        if ( v51 )
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v99 + 8) + 48LL))(
            v44,
            v77,
            v100,
            v99);
      }
      else
      {
        v44 = 0;
      }
      v104 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
      if ( v168 )
        ++*v168;
      v104(v44, v77, 1, 1);
      v105 = v98(v44, v77, v44, 0, 1, 0);
      if ( !v105 )
        goto LABEL_189;
LABEL_127:
      v106 = v172;
      v172 = (_DWORD *)v105;
      if ( v106 )
      {
        v51 = (*v106)-- == 1;
        if ( v51 )
          (*(void (**)(void))(*((_QWORD *)v106 + 1) + 48LL))();
      }
      v44 = v155;
      v155 = v44;
      if ( (_DWORD)v44 != 3 )
      {
        v137 = *(__int64 (__fastcall **)(__int64, __int64, __int64, char *))(qword_3F30 + 64);
        if ( v171 )
          ++*v171;
        v138 = (_DWORD *)v45[12];
        if ( v138 )
          ++*v138;
        v139 = v137(v44, v77, 4, v161);
        if ( !v139 )
          goto LABEL_247;
        v44 = v139;
        v140 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v139, v77, v47, v139);
        v51 = (*(_DWORD *)v44)-- == 1;
        if ( v51 )
          (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v47, v44);
        if ( v140 )
        {
          if ( v140 == -1 )
            goto LABEL_247;
          v141 = v165;
          if ( v165 )
            ++*v165;
          v142 = v171;
          if ( v171 )
            ++*v171;
          v143 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
          v144 = v45[13];
          if ( v144 )
          {
            ++*(_DWORD *)v144;
            v154 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
                     v144,
                     v77,
                     v144,
                     v161,
                     1);
            v51 = (*(_DWORD *)v144)-- == 1;
            if ( v51 )
              (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v144 + 8) + 48LL))(
                v144,
                v77,
                v145,
                v144);
          }
          else
          {
            v154 = 0;
          }
          v146 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
          v147 = (_DWORD *)v45[12];
          if ( v147 )
            ++*v147;
          if ( v172 )
            ++*v172;
          v146(v144, v77, 2, 1);
          v148 = v143(v144, v77, v154, 0, 1, 0);
          v44 = v148;
          if ( v141 && v142 && v148 )
          {
            v149 = (*(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, __int64))(qword_3F30 + 424))(
                     v148,
                     v77,
                     v142,
                     v141,
                     v148);
            v51 = (*v141)-- == 1;
            if ( !v51 )
              goto LABEL_238;
          }
          else
          {
            v149 = -1;
            if ( !v141 )
              goto LABEL_238;
            v51 = (*v141)-- == 1;
            if ( !v51 )
              goto LABEL_238;
          }
          (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v141 + 1) + 48LL))(
            v44,
            v77,
            v47,
            v141);
LABEL_238:
          if ( v142 )
          {
            v51 = (*v142)-- == 1;
            if ( v51 )
              (*(void (__fastcall **)(__int64, __int64, __int64, _DWORD *))(*((_QWORD *)v142 + 1) + 48LL))(
                v44,
                v77,
                v47,
                v142);
          }
          if ( v44 )
          {
            v51 = (*(_DWORD *)v44)-- == 1;
            if ( v51 )
              (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(
                v44,
                v77,
                v47,
                v44);
          }
          if ( v149 )
            goto LABEL_247;
        }
      }
    }
    v151 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
    v101 = *(unsigned int (__fastcall **)(__int64, __int64, __int64, char *, __int64, _DWORD **))(qword_3F30 + 152);
    v44 = (__int64)v168;
    if ( v168 )
      ++*v168;
    v102 = v45[4];
    if ( !v102 )
    {
      v103 = 0;
      if ( !v44 )
        goto LABEL_135;
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
      {
LABEL_121:
        if ( !v102 )
          goto LABEL_135;
        goto LABEL_133;
      }
      goto LABEL_117;
    }
    ++*(_DWORD *)v102;
    if ( v44 )
    {
      v103 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v44, v77, v102, v44);
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
        goto LABEL_121;
LABEL_117:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v94, v44);
      if ( !v102 )
        goto LABEL_135;
      goto LABEL_133;
    }
    v103 = 0;
LABEL_133:
    v51 = (*(_DWORD *)v102)-- == 1;
    if ( v51 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v102 + 8) + 48LL))(v44, v77, v94, v102);
LABEL_135:
    v107 = *(void (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 40);
    v108 = (_DWORD *)v45[9];
    if ( v108 )
      ++*v108;
    v109 = (_DWORD *)v45[7];
    if ( v109 )
      ++*v109;
    v107(v44, v77, 2, 1);
    v110 = v151(v44, v77, v103, 0, 1, 0);
    if ( v101(v44, v77, v110, v161, 2, &v173) == -1 || !v173 )
      goto LABEL_189;
    v112 = v169;
    v169 = v173;
    if ( v112 )
    {
      v51 = (*v112)-- == 1;
      if ( v51 )
        (*(void (**)(void))(*((_QWORD *)v112 + 1) + 48LL))();
    }
    if ( !v174 )
      goto LABEL_189;
    v113 = v170;
    v170 = v174;
    if ( v113 )
    {
      v51 = (*v113)-- == 1;
      if ( v51 )
        (*(void (**)(void))(*((_QWORD *)v113 + 1) + 48LL))();
    }
    v152 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
    v114 = v45[10];
    if ( v114 )
    {
      ++*(_DWORD *)v114;
      v156 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
               v114,
               v77,
               v114,
               v161,
               1);
      v51 = (*(_DWORD *)v114)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v114 + 8) + 48LL))(
          v114,
          v77,
          v111,
          v114);
    }
    else
    {
      v156 = 0;
    }
    v158 = *(void (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
    v115 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD))(qword_3F30 + 48);
    v44 = (__int64)v169;
    if ( v169 )
      ++*v169;
    v116 = v45[8];
    if ( !v116 )
    {
      v117 = 0;
      if ( !v44 )
        goto LABEL_166;
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
      {
LABEL_161:
        if ( !v116 )
          goto LABEL_166;
        goto LABEL_164;
      }
      goto LABEL_157;
    }
    ++*(_DWORD *)v116;
    if ( v44 )
    {
      v117 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v44, v77, v116, v44);
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
        goto LABEL_161;
LABEL_157:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v111, v44);
      if ( !v116 )
        goto LABEL_166;
      goto LABEL_164;
    }
    v117 = 0;
LABEL_164:
    v51 = (*(_DWORD *)v116)-- == 1;
    if ( v51 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v116 + 8) + 48LL))(v44, v77, v111, v116);
LABEL_166:
    v118 = v115(v44, v77, v117, 0, 0, 0);
    v158(v44, v77, 1, 1, v118);
    v119 = v152(v44, v77, v156, 0, 1, 0);
    if ( !v119 )
      goto LABEL_189;
    v121 = v171;
    v171 = (_DWORD *)v119;
    if ( v121 )
    {
      v51 = (*v121)-- == 1;
      if ( v51 )
        (*(void (**)(void))(*((_QWORD *)v121 + 1) + 48LL))();
    }
    v153 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, __int64, _QWORD))(qword_3F30 + 48);
    v122 = v45[10];
    if ( v122 )
    {
      ++*(_DWORD *)v122;
      v159 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
               v122,
               v77,
               v122,
               v161,
               1);
      v51 = (*(_DWORD *)v122)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v122 + 8) + 48LL))(
          v122,
          v77,
          v120,
          v122);
    }
    else
    {
      v159 = 0;
    }
    v157 = *(void (__fastcall **)(__int64, __int64, __int64, __int64, __int64))(qword_3F30 + 40);
    v123 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _QWORD, _QWORD, _QWORD))(qword_3F30 + 48);
    v44 = (__int64)v170;
    if ( v170 )
      ++*v170;
    v124 = v45[8];
    if ( !v124 )
    {
      v125 = 0;
      if ( !v44 )
        goto LABEL_188;
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
      {
LABEL_183:
        if ( !v124 )
          goto LABEL_188;
        goto LABEL_186;
      }
      goto LABEL_179;
    }
    ++*(_DWORD *)v124;
    if ( v44 )
    {
      v125 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 384))(v44, v77, v124, v44);
      v51 = (*(_DWORD *)v44)-- == 1;
      if ( !v51 )
        goto LABEL_183;
LABEL_179:
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v120, v44);
      if ( !v124 )
        goto LABEL_188;
      goto LABEL_186;
    }
    v125 = 0;
LABEL_186:
    v51 = (*(_DWORD *)v124)-- == 1;
    if ( v51 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v124 + 8) + 48LL))(v44, v77, v120, v124);
LABEL_188:
    v126 = v123(v44, v77, v125, 0, 0, 0);
    v157(v44, v77, 1, 1, v126);
    v105 = v153(v44, v77, v159, 0, 1, 0);
    if ( v105 )
      goto LABEL_127;
LABEL_189:
    (*(void (__fastcall **)(__int64, __int64, _DWORD **, _DWORD **, _DWORD **))(qword_3F30 + 80))(
      v44,
      v77,
      &v176,
      &v160,
      &v175);
    v127 = *(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64, __int64))(qword_3F30 + 64);
    v44 = (__int64)v160;
    if ( v160 )
      ++*v160;
    v128 = v45[11];
    if ( v128 )
    {
      ++*(_DWORD *)v128;
      v130 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, char *, __int64))(qword_3F30 + 96))(
               v44,
               v77,
               v128,
               v161,
               1);
      v51 = (*(_DWORD *)v128)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v128 + 8) + 48LL))(
          v44,
          v77,
          v129,
          v128);
    }
    else
    {
      v130 = 0;
    }
    v131 = v127(v44, v77, 10, v161, v44, v130);
    if ( !v131 )
      break;
    v44 = v131;
    v133 = (*(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_3F30 + 408))(v131, v77, v132, v131);
    v51 = (*(_DWORD *)v44)-- == 1;
    if ( v51 )
      (*(void (__fastcall **)(__int64, __int64, __int64, __int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44, v77, v47, v44);
    if ( v133 != 1 )
      break;
    v134 = v160;
    if ( v160 )
    {
      v51 = (*v160)-- == 1;
      if ( v51 )
        (*(void (**)(void))(*((_QWORD *)v134 + 1) + 48LL))();
    }
    v135 = v176;
    if ( v176 )
    {
      v51 = (*v176)-- == 1;
      if ( v51 )
        (*(void (**)(void))(*((_QWORD *)v135 + 1) + 48LL))();
    }
    v136 = v175;
    v44 = 3;
    if ( v175 )
    {
      v51 = (*v175)-- == 1;
      if ( v51 )
        (*(void (__fastcall **)(__int64))(*((_QWORD *)v136 + 1) + 48LL))(3);
    }
    v155 = 3;
  }
  (*(void (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, _DWORD *))(qword_3F30 + 136))(
    v44,
    v77,
    v176,
    v160,
    v175);
  v51 = (*(_DWORD *)v77)-- == 1;
  if ( v51 )
    goto LABEL_248;
LABEL_249:
  if ( v78 )
    goto LABEL_250;
  v53 = (__int64)v165;
  if ( v165 )
    ++*v165;
LABEL_256:
  v61 = v164;
  if ( v164 )
    goto LABEL_251;
LABEL_257:
  v54 = v165;
  if ( !v165 )
    goto LABEL_258;
LABEL_11:
  v51 = (*v54)-- == 1;
  if ( !v51 )
    goto LABEL_258;
  (*(void (__fastcall **)(__int64, __int64))(*((_QWORD *)v54 + 1) + 48LL))(v44, v53);
  v55 = v166;
  if ( !v166 )
LABEL_264:
    JUMPOUT(0x3DF0);
LABEL_259:
  v51 = (*v55)-- == 1;
  if ( !v51 )
    goto LABEL_264;
  return sub_3DED(
           v44,
           v53,
           v47,
           (_DWORD)v55,
           v48,
           v49,
           a14,
           a15,
           a16,
           a17,
           a18,
           a19,
           a20,
           a21,
           a22,
           a23,
           a24,
           a25,
           a26,
           a27,
           a28,
           a29,
           a30,
           a31,
           a32,
           a33,
           a34,
           a35,
           a36,
           a37,
           a38,
           a39,
           a40,
           a41,
           a42,
           a43);
}

// 0x3ded
// positive sp value has been detected, the output may be wrong!
_DWORD *__fastcall sub_3DED(__int64 a1, _DWORD *a2)
{
  __int64 v2; // rax
  int v3; // ebx
  __int64 v4; // rdx
  bool v5; // zf
  __int64 v6; // rcx
  __int64 v8; // [rsp-B0h] [rbp-B0h]
  __int64 v9; // [rsp-A8h] [rbp-A8h]
  __int64 v10; // [rsp-A0h] [rbp-A0h]
  __int64 v11; // [rsp-98h] [rbp-98h]
  __int64 v12; // [rsp-90h] [rbp-90h]
  __int64 v13; // [rsp-88h] [rbp-88h]

  (*(void (**)(void))(v2 + 48))();
  if ( v8 )
  {
    v5 = (*(_DWORD *)v8)-- == 1;
    if ( v5 )
      (*(void (**)(void))(*(_QWORD *)(v8 + 8) + 48LL))();
  }
  if ( v9 )
  {
    v5 = (*(_DWORD *)v9)-- == 1;
    if ( v5 )
      (*(void (**)(void))(*(_QWORD *)(v9 + 8) + 48LL))();
  }
  if ( v10 )
  {
    v5 = (*(_DWORD *)v10)-- == 1;
    if ( v5 )
      (*(void (**)(void))(*(_QWORD *)(v10 + 8) + 48LL))();
  }
  if ( v11 )
  {
    v5 = (*(_DWORD *)v11)-- == 1;
    if ( v5 )
      (*(void (**)(void))(*(_QWORD *)(v11 + 8) + 48LL))();
  }
  if ( v12 && (v5 = *(_DWORD *)v12 == 1, --*(_DWORD *)v12, v5) )
  {
    (*(void (**)(void))(*(_QWORD *)(v12 + 8) + 48LL))();
    v6 = v13;
    if ( !v13 )
      goto LABEL_17;
  }
  else
  {
    v6 = v13;
    if ( !v13 )
      goto LABEL_17;
  }
  v5 = (*(_DWORD *)v6)-- == 1;
  if ( v5 )
  {
    (*(void (**)(void))(*(_QWORD *)(v6 + 8) + 48LL))();
    if ( v3 == 1 )
      goto LABEL_18;
    goto LABEL_24;
  }
LABEL_17:
  if ( v3 == 1 )
  {
LABEL_18:
    (*(void (__fastcall **)(__int64, _DWORD *, __int64, __int64))(qword_3F30 + 56))(a1, a2, v4, 1);
    return 0;
  }
LABEL_24:
  if ( a2 )
    return a2;
  a2 = *(_DWORD **)(qword_3F30 + 224);
  if ( a2 )
  {
    ++*a2;
    return a2;
  }
  return 0;
}
