// 0x180017160 MergingLogic_process_merging

void *__fastcall MergingLogic_process_merging(void *frame, void *args)
{
  __int64 v4; // r14
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  __int64 *v6; // r14
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v8; // rsi
  __int64 v9; // rbx
  bool v10; // zf
  __int64 v11; // rdi
  __int64 v12; // r15
  __int64 (__fastcall *v13)(__int64, __int64, __int64); // rbp
  __int64 (__fastcall *v14)(_QWORD, _QWORD, _QWORD); // rsi
  _DWORD *v15; // rbx
  __int64 (__fastcall *v16)(_QWORD, _DWORD *, __int64, _QWORD); // rdi
  _DWORD *v17; // rdx
  _DWORD *v18; // r13
  __int64 v19; // rax
  __int64 v20; // rax
  int v21; // edi
  __int64 v22; // rax
  __int64 v23; // rax
  __int64 (__fastcall *v24)(char *, __int64, _DWORD *, __int64); // r12
  _DWORD *v25; // rsi
  _DWORD *v26; // rbp
  __int64 v27; // rbx
  __int64 v28; // rdi
  __int64 v29; // rbx
  __int64 v30; // rbp
  __int64 v31; // rax
  __int64 v32; // rsi
  int v33; // edi
  _DWORD *v34; // rbp
  __int64 v35; // rdi
  __int64 v36; // rsi
  int v37; // ebx
  __int64 (__fastcall *v38)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v39; // rsi
  __int64 v40; // rbx
  __int64 v41; // rdi
  __int64 v42; // r15
  _DWORD *v43; // rbp
  __int64 v44; // rdi
  __int64 v45; // rsi
  int v46; // ebx
  _DWORD *v47; // rcx
  _DWORD *v48; // rcx
  __int64 (__fastcall *v49)(__int64, __int64, __int64); // rbx
  __int64 (__fastcall *v50)(_QWORD, _QWORD, _QWORD); // rsi
  _DWORD *v51; // rdi
  __int64 (__fastcall *v52)(_QWORD, _DWORD *, __int64, _QWORD); // rbp
  _DWORD *v53; // rdx
  __int64 v54; // rax
  _DWORD *v55; // r9
  __int64 v56; // rax
  __int64 v57; // rax
  __int64 v58; // rax
  _DWORD *v59; // rbx
  __int64 v60; // rdi
  __int64 v61; // rsi
  __int64 v62; // rdi
  _DWORD *v63; // rax
  _DWORD *v64; // rdi
  __int64 v65; // rbx
  __int64 v66; // rsi
  __int64 v67; // rbx
  _DWORD *v68; // rax
  _DWORD *v69; // rdi
  __int64 v70; // rsi
  __int64 v71; // rbx
  __int64 v72; // rsi
  _DWORD *v73; // r12
  _DWORD *v74; // r13
  _DWORD *v75; // r15
  _DWORD *v76; // rdi
  __int64 v77; // rbx
  __int64 v78; // rsi
  __int64 v79; // rdi
  _DWORD *v80; // rbx
  _DWORD *v81; // rbp
  __int64 v82; // rdi
  __int64 v83; // rsi
  __int64 v84; // rdi
  __int64 v85; // rbp
  __int64 v86; // rax
  __int64 v87; // rax
  _DWORD *v88; // rsi
  _DWORD *v89; // rcx
  int v90; // edi
  __int64 v91; // rsi
  int v92; // edi
  __int64 (__fastcall *v93)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v94; // rdi
  __int64 v95; // r12
  __int64 v96; // rsi
  __int64 v97; // rbx
  __int64 v98; // rdi
  __int64 (__fastcall *v99)(__int64, __int64, __int64); // rsi
  _DWORD *v100; // rbp
  __int64 v101; // rbx
  __int64 v102; // rdi
  _DWORD *v103; // r9
  __int64 v104; // rax
  __int64 v105; // rax
  _DWORD *v106; // rcx
  _DWORD *v107; // rax
  _DWORD *v108; // rcx
  _DWORD *v109; // rsi
  int v110; // edi
  _DWORD *v111; // rdi
  __int64 v112; // rax
  _DWORD *v113; // rcx
  __int64 (__fastcall *v114)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v115; // rdi
  __int64 v116; // r13
  __int64 (__fastcall *v117)(__int64, __int64, _DWORD *, __int64); // r15
  _DWORD *v118; // rdi
  __int64 v119; // rsi
  __int64 v120; // rbp
  _BOOL8 v121; // rbx
  __int64 v122; // rax
  __int64 v123; // rax
  __int64 v124; // rsi
  int v125; // edi
  __int64 (__fastcall *v126)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v127; // rbp
  __int64 v128; // rdi
  __int64 v129; // rsi
  __int64 (__fastcall *v130)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v131; // rsi
  __int64 v132; // r13
  __int64 (__fastcall *v133)(__int64, __int64, _DWORD *, __int64); // r15
  _DWORD *v134; // rdi
  __int64 v135; // rsi
  __int64 v136; // rbp
  __int64 v137; // rax
  __int64 v138; // rax
  __int64 v139; // rsi
  int v140; // edi
  __int64 (__fastcall *v141)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v142; // rbp
  __int64 v143; // rdi
  __int64 v144; // rsi
  __int64 (__fastcall *v145)(__int64, __int64); // rax
  __int64 v146; // rax
  __int64 v147; // rax
  __int64 v148; // rdi
  __int64 v149; // rcx
  int v150; // esi
  __int64 (__fastcall *v151)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v152; // rcx
  _DWORD *v153; // rdx
  __int64 (__fastcall *v154)(__int64, __int64); // rax
  __int64 v155; // rax
  __int64 v156; // rax
  __int64 (__fastcall *v157)(_QWORD, _DWORD *, __int64, _QWORD); // rbp
  _DWORD *v158; // rdx
  __int64 (__fastcall *v159)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v160; // rbx
  __int64 v161; // rdi
  __int64 v162; // rsi
  __int64 (__fastcall *v163)(__int64, __int64); // rax
  __int64 v164; // rax
  _DWORD *v165; // rax
  _DWORD *v166; // rcx
  __int64 (__fastcall *v167)(char *, __int64, _DWORD *); // rbp
  _DWORD *v168; // r9
  __int64 v169; // rax
  __int64 v170; // rsi
  int v171; // edi
  __int64 (__fastcall *v172)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v173; // rsi
  __int64 v174; // rbx
  __int64 v175; // rdi
  _DWORD *v176; // rbx
  __int64 v177; // rdi
  __int64 v178; // rsi
  __int64 (__fastcall *v179)(__int64, __int64, __int64); // r12
  __int64 (__fastcall *v180)(_QWORD, _DWORD *, __int64, _QWORD); // rbx
  _DWORD *v181; // rdi
  __int64 (__fastcall *v182)(_QWORD, _DWORD *, __int64, _QWORD); // rsi
  _DWORD *v183; // rdx
  __int64 v184; // rsi
  _DWORD *v185; // rbp
  __int64 (__fastcall *v186)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v187; // rdx
  __int64 v188; // rax
  _DWORD *v189; // rcx
  __int64 v190; // rax
  __int64 v191; // rax
  __int64 v192; // rax
  __int64 v193; // rbx
  __int64 v194; // rdi
  int v195; // ebp
  _DWORD *v196; // rcx
  _DWORD *v197; // rcx
  _DWORD *v198; // rcx
  _DWORD *v199; // rcx
  __int64 v200; // rcx
  _DWORD *v202; // rbx
  __int64 v203; // rsi
  __int64 (__fastcall *v204)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v205; // rdx
  __int64 v206; // rax
  __int64 v207; // rsi
  _DWORD *v208; // rbp
  __int64 v209; // rbx
  int v210; // edi
  _DWORD *v211; // rbx
  __int64 v212; // rsi
  __int64 (__fastcall *v213)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v214; // rdx
  __int64 v215; // rax
  __int64 v216; // rsi
  _DWORD *v217; // rbp
  __int64 v218; // rbx
  int v219; // edi
  __int64 (__fastcall *v220)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64); // [rsp+68h] [rbp-E0h]
  __int64 v221; // [rsp+68h] [rbp-E0h]
  __int64 v222; // [rsp+68h] [rbp-E0h]
  char v223[8]; // [rsp+70h] [rbp-D8h] BYREF
  __int64 v224; // [rsp+78h] [rbp-D0h]
  __int64 v225; // [rsp+88h] [rbp-C0h]
  _DWORD *v226; // [rsp+90h] [rbp-B8h] BYREF
  _DWORD *v227; // [rsp+98h] [rbp-B0h]
  _DWORD *v228; // [rsp+A0h] [rbp-A8h]
  _DWORD *v229; // [rsp+A8h] [rbp-A0h]
  _DWORD *v230; // [rsp+B0h] [rbp-98h]
  _DWORD *v231; // [rsp+B8h] [rbp-90h]
  __int64 v232; // [rsp+C0h] [rbp-88h]
  __int64 v233; // [rsp+D0h] [rbp-78h]
  __int64 v234; // [rsp+D8h] [rbp-70h]
  __int64 v235; // [rsp+E0h] [rbp-68h]
  __int64 v236; // [rsp+E8h] [rbp-60h]
  _DWORD *v237; // [rsp+F0h] [rbp-58h]
  _DWORD *v238; // [rsp+F8h] [rbp-50h]
  __int64 (__fastcall *v239)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, __int64); // [rsp+100h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v223, 0, 88);
  v224 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v225 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v223, args, 2, &v226) )
    return 0;
  v6 = (__int64 *)(v4 + 24);
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v8 = *v6;
  if ( *v6 )
  {
    ++*(_DWORD *)v8;
    v9 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v223, v8, 1);
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
    {
      v11 = v6[1];
      if ( v11 )
        goto LABEL_7;
LABEL_12:
      v12 = 0;
      if ( !v9 )
        goto LABEL_16;
      v10 = (*(_DWORD *)v9)-- == 1;
      if ( v10 )
        goto LABEL_9;
LABEL_14:
      if ( !v11 )
        goto LABEL_16;
LABEL_15:
      v10 = (*(_DWORD *)v11)-- == 1;
      if ( !v10 )
        goto LABEL_16;
LABEL_35:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
      goto LABEL_16;
    }
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v11 = v6[1];
    if ( !v11 )
      goto LABEL_12;
  }
  else
  {
    v9 = 0;
    v11 = v6[1];
    if ( !v11 )
      goto LABEL_12;
  }
LABEL_7:
  ++*(_DWORD *)v11;
  if ( !v9 )
  {
    v12 = 0;
    v10 = (*(_DWORD *)v11)-- == 1;
    if ( !v10 )
      goto LABEL_16;
    goto LABEL_35;
  }
  v12 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v9, v11);
  v10 = (*(_DWORD *)v9)-- == 1;
  if ( !v10 )
    goto LABEL_14;
LABEL_9:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
  if ( v11 )
    goto LABEL_15;
LABEL_16:
  v13 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v14 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
  v15 = (_DWORD *)v6[2];
  v16 = (__int64 (__fastcall *)(_QWORD, _DWORD *, __int64, _QWORD))v14;
  if ( v15 )
  {
    ++*v15;
    v16 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
  }
  v17 = v227;
  if ( v227 )
    ++*v227;
  v18 = 0;
  v19 = v16(0, v17, 0xFFFFFFFFLL, 0);
  v20 = v14(2, v15, v19);
  v21 = 1;
  v22 = v13(1, 1, v20);
  v23 = v7(0, v12, 1, 0, v22, 0);
  if ( !v23 )
    goto LABEL_526;
  v10 = (*(_DWORD *)v23)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v23 + 8) + 48LL))(v23);
  v24 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 64);
  v25 = v227;
  if ( v227 )
    ++*v227;
  v26 = v226;
  if ( v226 )
    ++*v226;
  v27 = v6[3];
  if ( !v27 )
  {
    v28 = 0;
    if ( !v26 )
      goto LABEL_40;
    v10 = (*v26)-- == 1;
    if ( v10 )
    {
LABEL_30:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v26 + 1) + 48LL))(v26);
      if ( !v27 )
      {
LABEL_40:
        v29 = v6[4];
        if ( v29 )
          goto LABEL_41;
        goto LABEL_47;
      }
      goto LABEL_39;
    }
LABEL_38:
    if ( !v27 )
      goto LABEL_40;
LABEL_39:
    v10 = (*(_DWORD *)v27)-- == 1;
    if ( !v10 )
      goto LABEL_40;
    goto LABEL_46;
  }
  ++*(_DWORD *)v27;
  if ( v26 )
  {
    v28 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v26, v27);
    v10 = (*v26)-- == 1;
    if ( v10 )
      goto LABEL_30;
    goto LABEL_38;
  }
  v28 = 0;
  v10 = (*(_DWORD *)v27)-- == 1;
  if ( !v10 )
    goto LABEL_40;
LABEL_46:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  v29 = v6[4];
  if ( v29 )
  {
LABEL_41:
    ++*(_DWORD *)v29;
    if ( !v28 )
    {
      v30 = 0;
      v10 = (*(_DWORD *)v29)-- == 1;
      if ( !v10 )
        goto LABEL_51;
      goto LABEL_66;
    }
    v30 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v28, v29);
    v10 = (*(_DWORD *)v28)-- == 1;
    if ( v10 )
      goto LABEL_43;
    goto LABEL_49;
  }
LABEL_47:
  v30 = 0;
  if ( !v28 )
    goto LABEL_51;
  v10 = (*(_DWORD *)v28)-- == 1;
  if ( v10 )
  {
LABEL_43:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
    if ( !v29 )
      goto LABEL_51;
LABEL_50:
    v10 = (*(_DWORD *)v29)-- == 1;
    if ( !v10 )
      goto LABEL_51;
LABEL_66:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
    goto LABEL_51;
  }
LABEL_49:
  if ( v29 )
    goto LABEL_50;
LABEL_51:
  v31 = v24(v223, 7, v25, v30);
  if ( !v31 )
    goto LABEL_525;
  v32 = v31;
  v33 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v31);
  v10 = (*(_DWORD *)v32)-- == 1;
  if ( v10 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
  if ( v33 == -1 )
    goto LABEL_525;
  if ( v33 )
  {
    v38 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v39 = *v6;
    if ( *v6 )
    {
      ++*(_DWORD *)v39;
      v40 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v223, v39, 1);
      v10 = (*(_DWORD *)v39)-- == 1;
      if ( v10 )
      {
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
        v41 = v6[1];
        if ( !v41 )
          goto LABEL_70;
        goto LABEL_95;
      }
    }
    else
    {
      v40 = 0;
    }
    v41 = v6[1];
    if ( !v41 )
    {
LABEL_70:
      v42 = 0;
      if ( !v40 )
        goto LABEL_116;
      v10 = (*(_DWORD *)v40)-- == 1;
      if ( !v10 )
        goto LABEL_72;
      goto LABEL_97;
    }
LABEL_95:
    ++*(_DWORD *)v41;
    if ( !v40 )
    {
      v42 = 0;
LABEL_114:
      v10 = (*(_DWORD *)v41)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
LABEL_116:
      v49 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
      v50 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
      v51 = (_DWORD *)v6[5];
      v52 = (__int64 (__fastcall *)(_QWORD, _DWORD *, __int64, _QWORD))v50;
      if ( v51 )
      {
        ++*v51;
        v52 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
      }
      v53 = v227;
      if ( v227 )
        ++*v227;
      v54 = v52(0, v53, 0xFFFFFFFFLL, 0);
      v55 = (_DWORD *)v6[6];
      if ( !v55 )
      {
LABEL_122:
        v56 = v50(3, v51, v54);
        v21 = 1;
        v57 = v49(1, 1, v56);
        v18 = 0;
        v58 = v38(0, v42, 1, 0, v57, 0);
        if ( v58 )
        {
          v10 = (*(_DWORD *)v58)-- == 1;
          if ( v10 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
          v18 = (_DWORD *)v6[7];
          if ( !v18 )
          {
LABEL_127:
            v21 = 2 - (v18 == 0);
            v47 = v226;
            if ( v226 )
              goto LABEL_110;
            goto LABEL_527;
          }
LABEL_126:
          ++*v18;
          goto LABEL_127;
        }
        goto LABEL_526;
      }
LABEL_121:
      ++*v55;
      goto LABEL_122;
    }
    v42 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v40, v41);
    v10 = (*(_DWORD *)v40)-- == 1;
    if ( !v10 )
    {
LABEL_72:
      if ( !v41 )
        goto LABEL_116;
      goto LABEL_114;
    }
LABEL_97:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
    if ( !v41 )
      goto LABEL_116;
    goto LABEL_114;
  }
  v34 = v226;
  if ( v226 )
    ++*v226;
  v35 = v6[8];
  if ( v35 )
    ++*(_DWORD *)v35;
  v36 = v6[7];
  if ( v36 && (++*(_DWORD *)v36, v34) && v35 )
  {
    v37 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v34, v35, v36);
    v10 = (*v34)-- == 1;
    if ( v10 )
LABEL_76:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v34 + 1) + 48LL))(v34);
  }
  else
  {
    v37 = -1;
    if ( v34 )
    {
      v10 = (*v34)-- == 1;
      if ( v10 )
        goto LABEL_76;
    }
  }
  if ( v35 )
  {
    v10 = (*(_DWORD *)v35)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v35 + 8) + 48LL))(v35);
  }
  if ( v36 )
  {
    v10 = (*(_DWORD *)v36)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  }
  v21 = 1;
  if ( !v37 )
  {
    v43 = v226;
    if ( v226 )
      ++*v226;
    v44 = v6[9];
    if ( v44 )
      ++*(_DWORD *)v44;
    v45 = v6[7];
    if ( v45 && (++*(_DWORD *)v45, v43) && v44 )
    {
      v46 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v43, v44, v45);
      v10 = (*v43)-- == 1;
      if ( v10 )
LABEL_101:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v43 + 1) + 48LL))(v43);
    }
    else
    {
      v46 = -1;
      if ( v43 )
      {
        v10 = (*v43)-- == 1;
        if ( v10 )
          goto LABEL_101;
      }
    }
    if ( v44 )
    {
      v10 = (*(_DWORD *)v44)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44);
    }
    if ( v45 )
    {
      v10 = (*(_DWORD *)v45)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
    }
    v21 = 1;
    if ( v46 )
      goto LABEL_109;
    v220 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, __int64, _QWORD, __int64))(qword_1800DEEA0 + 48);
    v59 = v226;
    if ( v226 )
      ++*v226;
    v60 = v6[10];
    if ( v60 )
    {
      ++*(_DWORD *)v60;
      if ( !v59 )
      {
        v61 = 0;
LABEL_141:
        v10 = (*(_DWORD *)v60)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v60 + 8) + 48LL))(v60);
LABEL_143:
        v62 = v6[11];
        if ( v62 )
        {
          ++*(_DWORD *)v62;
          if ( !v61 )
          {
            v236 = 0;
LABEL_153:
            v10 = (*(_DWORD *)v62)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
LABEL_155:
            v239 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *, _DWORD *, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
            v63 = (_DWORD *)v6[4];
            if ( v63 )
              ++*v63;
            v64 = v226;
            if ( v226 )
              ++*v226;
            v65 = v6[3];
            v238 = v63;
            if ( v65 )
            {
              ++*(_DWORD *)v65;
              if ( !v64 )
              {
                v66 = 0;
LABEL_169:
                v10 = (*(_DWORD *)v65)-- == 1;
                if ( v10 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v65 + 8) + 48LL))(v65);
LABEL_171:
                v67 = v6[4];
                if ( v67 )
                {
                  ++*(_DWORD *)v67;
                  if ( !v66 )
                  {
                    v235 = 0;
LABEL_181:
                    v10 = (*(_DWORD *)v67)-- == 1;
                    if ( v10 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
LABEL_183:
                    v68 = (_DWORD *)v6[12];
                    if ( v68 )
                      ++*v68;
                    v237 = v68;
                    v69 = v226;
                    if ( v226 )
                      ++*v226;
                    v70 = v6[3];
                    if ( v70 )
                    {
                      ++*(_DWORD *)v70;
                      if ( !v69 )
                      {
                        v71 = 0;
LABEL_197:
                        v10 = (*(_DWORD *)v70)-- == 1;
                        if ( v10 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v70 + 8) + 48LL))(v70);
LABEL_199:
                        v72 = v6[12];
                        if ( v72 )
                        {
                          ++*(_DWORD *)v72;
                          if ( !v71 )
                          {
                            v234 = 0;
LABEL_209:
                            v10 = (*(_DWORD *)v72)-- == 1;
                            if ( v10 )
                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
LABEL_211:
                            v73 = (_DWORD *)v6[13];
                            if ( v73 )
                              ++*v73;
                            v74 = v227;
                            if ( v227 )
                              ++*v227;
                            v75 = (_DWORD *)v6[14];
                            if ( v75 )
                              ++*v75;
                            v76 = v226;
                            if ( v226 )
                              ++*v226;
                            v77 = v6[3];
                            if ( v77 )
                            {
                              ++*(_DWORD *)v77;
                              if ( !v76 )
                              {
                                v78 = 0;
LABEL_229:
                                v10 = (*(_DWORD *)v77)-- == 1;
                                if ( v10 )
                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v77 + 8) + 48LL))(v77);
LABEL_231:
                                v79 = v6[14];
                                if ( v79 )
                                {
                                  ++*(_DWORD *)v79;
                                  if ( !v78 )
                                  {
                                    v233 = 0;
LABEL_241:
                                    v10 = (*(_DWORD *)v79)-- == 1;
                                    if ( v10 )
                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v79 + 8) + 48LL))(v79);
LABEL_243:
                                    v80 = (_DWORD *)v6[15];
                                    if ( v80 )
                                      ++*v80;
                                    v81 = v226;
                                    if ( v226 )
                                      ++*v226;
                                    v82 = v6[3];
                                    if ( v82 )
                                    {
                                      ++*(_DWORD *)v82;
                                      if ( !v81 )
                                      {
                                        v83 = 0;
LABEL_257:
                                        v10 = (*(_DWORD *)v82)-- == 1;
                                        if ( v10 )
                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
LABEL_259:
                                        v84 = v6[15];
                                        if ( v84 )
                                        {
                                          ++*(_DWORD *)v84;
                                          if ( !v83 )
                                          {
                                            v85 = 0;
LABEL_269:
                                            v10 = (*(_DWORD *)v84)-- == 1;
                                            if ( v10 )
                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v84 + 8) + 48LL))(v84);
LABEL_271:
                                            v86 = v239(3, 5, v238, v235, v237, v234, v73, v74, v75, v233, v80, v85);
                                            v18 = 0;
                                            v21 = 1;
                                            v87 = v220(0, v236, 0, 1, 0, v86);
                                            if ( !v87 )
                                              goto LABEL_526;
                                            v88 = (_DWORD *)v87;
                                            v89 = v228;
                                            v228 = (_DWORD *)v87;
                                            if ( v89 )
                                            {
                                              v10 = (*v89)-- == 1;
                                              if ( v10 )
                                                (*(void (**)(void))(*((_QWORD *)v89 + 1) + 48LL))();
                                              v88 = v228;
                                              if ( !v228 )
                                                goto LABEL_109;
                                            }
                                            ++*v88;
                                            v90 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v88);
                                            v10 = (*v88)-- == 1;
                                            if ( v10 )
                                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v88 + 1) + 48LL))(v88);
                                            if ( v90 < 0 )
                                              goto LABEL_525;
                                            if ( v90 )
                                            {
                                              v91 = *(_QWORD *)(qword_1800DEEA0 + 240);
                                              if ( !v91 )
                                                goto LABEL_525;
                                            }
                                            else
                                            {
                                              v91 = *(_QWORD *)(qword_1800DEEA0 + 232);
                                              if ( !v91 )
                                                goto LABEL_525;
                                            }
                                            ++*(_DWORD *)v91;
                                            v92 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v91);
                                            v10 = (*(_DWORD *)v91)-- == 1;
                                            if ( v10 )
                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v91 + 8) + 48LL))(v91);
                                            if ( v92 == -1 )
                                            {
LABEL_525:
                                              v18 = 0;
                                              v21 = 1;
                                              goto LABEL_526;
                                            }
                                            if ( !v92 )
                                            {
                                              v93 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                              v94 = v6[18];
                                              if ( v94 )
                                              {
                                                ++*(_DWORD *)v94;
                                                v95 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                        v223,
                                                        v94,
                                                        1);
                                                v10 = (*(_DWORD *)v94)-- == 1;
                                                if ( v10 )
                                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v94 + 8) + 48LL))(v94);
                                              }
                                              else
                                              {
                                                v95 = 0;
                                              }
                                              v99 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
                                              v100 = v226;
                                              if ( v226 )
                                                ++*v226;
                                              v101 = v6[3];
                                              if ( v101 )
                                              {
                                                ++*(_DWORD *)v101;
                                                if ( !v100 )
                                                {
                                                  v102 = 0;
LABEL_316:
                                                  v10 = (*(_DWORD *)v101)-- == 1;
                                                  if ( v10 )
                                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v101 + 8) + 48LL))(v101);
LABEL_318:
                                                  v103 = (_DWORD *)v6[19];
                                                  if ( v103 )
                                                    ++*v103;
                                                  v104 = v99(1, 2, v102);
                                                  v18 = 0;
                                                  v105 = v93(0, v95, 1, 0, v104, 0);
                                                  if ( !v105 )
                                                    goto LABEL_599;
                                                  v106 = v229;
                                                  v229 = (_DWORD *)v105;
                                                  if ( v106 )
                                                  {
                                                    v10 = (*v106)-- == 1;
                                                    if ( v10 )
                                                      (*(void (**)(void))(*((_QWORD *)v106 + 1) + 48LL))();
                                                  }
                                                  v107 = (_DWORD *)v6[7];
                                                  if ( !v107 )
                                                    goto LABEL_525;
                                                  ++*v107;
                                                  v108 = v230;
                                                  v230 = v107;
                                                  if ( v108 )
                                                  {
                                                    v10 = (*v108)-- == 1;
                                                    if ( v10 )
                                                      (*(void (**)(void))(*((_QWORD *)v108 + 1) + 48LL))();
                                                  }
                                                  v109 = v229;
                                                  if ( !v229 )
                                                    goto LABEL_525;
                                                  ++*v229;
                                                  v110 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v109);
                                                  v10 = (*v109)-- == 1;
                                                  if ( v10 )
                                                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v109 + 1) + 48LL))(v109);
                                                  if ( v110 == -1 )
                                                    goto LABEL_525;
                                                  if ( !v110 )
                                                  {
                                                    v111 = v228;
                                                    if ( !v228 )
                                                      goto LABEL_525;
                                                    ++*v228;
                                                    v221 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 400))(v111);
                                                    if ( !v221 )
                                                      goto LABEL_525;
                                                    v10 = (*v111)-- == 1;
                                                    if ( v10 )
                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v111 + 1) + 48LL))(v111);
                                                    while ( 1 )
                                                    {
                                                      do
                                                      {
                                                        while ( 1 )
                                                        {
                                                          v112 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v221);
                                                          if ( !v112 )
                                                          {
                                                            v121 = (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() != 0;
LABEL_450:
                                                            v10 = (*(_DWORD *)v221)-- == 1;
                                                            if ( v10 )
                                                              (*(void (**)(void))(*(_QWORD *)(v221 + 8) + 48LL))();
                                                            if ( !v121 )
                                                            {
LABEL_453:
                                                              v165 = v230;
                                                              v167 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_1800DEEA0 + 64);
                                                              if ( v230 )
                                                                goto LABEL_454;
                                                              v165 = 0;
                                                              v168 = (_DWORD *)v6[7];
                                                              if ( !v168 )
                                                                goto LABEL_456;
LABEL_455:
                                                              ++*v168;
                                                              goto LABEL_456;
                                                            }
                                                            goto LABEL_525;
                                                          }
                                                          v113 = v231;
                                                          v231 = (_DWORD *)v112;
                                                          if ( v113 )
                                                          {
                                                            v10 = (*v113)-- == 1;
                                                            if ( v10 )
                                                              (*(void (**)(void))(*((_QWORD *)v113 + 1) + 48LL))();
                                                          }
                                                          v114 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                          v115 = v6[21];
                                                          if ( v115 )
                                                          {
                                                            ++*(_DWORD *)v115;
                                                            v116 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                                     v223,
                                                                     v115,
                                                                     1);
                                                            v10 = (*(_DWORD *)v115)-- == 1;
                                                            if ( v10 )
                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v115 + 8)
                                                                                              + 48LL))(v115);
                                                          }
                                                          else
                                                          {
                                                            v116 = 0;
                                                          }
                                                          v117 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
                                                          v118 = v231;
                                                          if ( v231 )
                                                            ++*v231;
                                                          v119 = v6[22];
                                                          if ( v119 )
                                                          {
                                                            ++*(_DWORD *)v119;
                                                            v120 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                                     v223,
                                                                     v119,
                                                                     1);
                                                            v10 = (*(_DWORD *)v119)-- == 1;
                                                            if ( v10 )
                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v119 + 8)
                                                                                              + 48LL))(v119);
                                                          }
                                                          else
                                                          {
                                                            v120 = 0;
                                                          }
                                                          LODWORD(v121) = 1;
                                                          v122 = v117(1, 2, v118, v120);
                                                          v123 = v114(0, v116, 1, 0, v122, 0);
                                                          if ( !v123 )
                                                            goto LABEL_450;
                                                          v124 = v123;
                                                          v125 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v123);
                                                          v10 = (*(_DWORD *)v124)-- == 1;
                                                          if ( v10 )
                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v124 + 8)
                                                                                            + 48LL))(v124);
                                                          if ( !v125 )
                                                            break;
                                                          if ( v125 == -1 )
                                                            goto LABEL_450;
                                                          v126 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                          v127 = v226;
                                                          if ( v226 )
                                                            ++*v226;
                                                          v128 = v6[23];
                                                          if ( v128 )
                                                          {
                                                            ++*(_DWORD *)v128;
                                                            if ( !v127 )
                                                            {
                                                              v129 = 0;
LABEL_390:
                                                              v10 = (*(_DWORD *)v128)-- == 1;
                                                              if ( v10 )
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v128 + 8)
                                                                                                + 48LL))(v128);
                                                              goto LABEL_392;
                                                            }
                                                            v129 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                                     v127,
                                                                     v128);
                                                            v10 = (*v127)-- == 1;
                                                            if ( v10 )
                                                              goto LABEL_361;
                                                          }
                                                          else
                                                          {
                                                            v129 = 0;
                                                            if ( !v127 )
                                                              goto LABEL_392;
                                                            v10 = (*v127)-- == 1;
                                                            if ( v10 )
                                                            {
LABEL_361:
                                                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v127 + 1)
                                                                                               + 48LL))(v127);
                                                              if ( v128 )
                                                                goto LABEL_390;
                                                              goto LABEL_392;
                                                            }
                                                          }
                                                          if ( v128 )
                                                            goto LABEL_390;
LABEL_392:
                                                          v145 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
                                                          if ( v231 )
                                                            ++*v231;
                                                          LODWORD(v121) = 1;
                                                          v146 = v145(1, 1);
                                                          v147 = v126(0, v129, 1, 0, v146, 0);
                                                          if ( v147 )
                                                          {
                                                            v148 = v147;
                                                            v149 = v232;
                                                            v232 = v147;
                                                            if ( !v149 )
                                                              goto LABEL_399;
                                                            v10 = (*(_DWORD *)v149)-- == 1;
                                                            if ( v10 )
                                                              (*(void (**)(void))(*(_QWORD *)(v149 + 8) + 48LL))();
                                                            v148 = v232;
                                                            if ( v232 )
                                                            {
LABEL_399:
                                                              ++*(_DWORD *)v148;
                                                              v150 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v148);
                                                              v10 = (*(_DWORD *)v148)-- == 1;
                                                              if ( v10 )
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v148 + 8)
                                                                                                + 48LL))(v148);
                                                              if ( !v150 )
                                                                continue;
                                                              if ( v150 != -1 )
                                                              {
                                                                v151 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
                                                                v152 = v230;
                                                                v153 = (_DWORD *)v6[24];
                                                                if ( v153 )
                                                                  ++*v153;
                                                                v230 = (_DWORD *)v151(v152, v153, 14);
                                                                if ( v230 )
                                                                  continue;
                                                              }
                                                            }
                                                          }
                                                          goto LABEL_450;
                                                        }
                                                        v130 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                        v131 = v6[21];
                                                        if ( v131 )
                                                        {
                                                          ++*(_DWORD *)v131;
                                                          v132 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                                   v223,
                                                                   v131,
                                                                   1);
                                                          v10 = (*(_DWORD *)v131)-- == 1;
                                                          if ( v10 )
                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v131 + 8)
                                                                                            + 48LL))(v131);
                                                        }
                                                        else
                                                        {
                                                          v132 = 0;
                                                        }
                                                        v133 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
                                                        v134 = v231;
                                                        if ( v231 )
                                                          ++*v231;
                                                        v135 = v6[25];
                                                        if ( v135 )
                                                        {
                                                          ++*(_DWORD *)v135;
                                                          v136 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                                   v223,
                                                                   v135,
                                                                   1);
                                                          v10 = (*(_DWORD *)v135)-- == 1;
                                                          if ( v10 )
                                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v135 + 8)
                                                                                            + 48LL))(v135);
                                                        }
                                                        else
                                                        {
                                                          v136 = 0;
                                                        }
                                                        LODWORD(v121) = 1;
                                                        v137 = v133(1, 2, v134, v136);
                                                        v138 = v130(0, v132, 1, 0, v137, 0);
                                                        if ( !v138 )
                                                          goto LABEL_450;
                                                        v139 = v138;
                                                        v140 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v138);
                                                        v10 = (*(_DWORD *)v139)-- == 1;
                                                        if ( v10 )
                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v139 + 8) + 48LL))(v139);
                                                      }
                                                      while ( !v140 );
                                                      if ( v140 == -1 )
                                                        goto LABEL_450;
                                                      v141 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                      v142 = v226;
                                                      if ( v226 )
                                                        ++*v226;
                                                      v143 = v6[26];
                                                      if ( !v143 )
                                                        break;
                                                      ++*(_DWORD *)v143;
                                                      if ( v142 )
                                                      {
                                                        v144 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                                 v142,
                                                                 v143);
                                                        v10 = (*v142)-- == 1;
                                                        if ( !v10 )
                                                          goto LABEL_409;
LABEL_387:
                                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v142 + 1) + 48LL))(v142);
                                                        if ( !v143 )
                                                          goto LABEL_414;
                                                        goto LABEL_412;
                                                      }
                                                      v144 = 0;
LABEL_412:
                                                      v10 = (*(_DWORD *)v143)-- == 1;
                                                      if ( v10 )
                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v143 + 8) + 48LL))(v143);
LABEL_414:
                                                      v154 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
                                                      if ( v231 )
                                                        ++*v231;
                                                      LODWORD(v121) = 1;
                                                      v155 = v154(1, 1);
                                                      v156 = v141(0, v144, 1, 0, v155, 0);
                                                      if ( !v156 )
                                                        goto LABEL_450;
                                                      v10 = (*(_DWORD *)v156)-- == 1;
                                                      if ( v10 )
                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v156 + 8) + 48LL))(v156);
                                                    }
                                                    v144 = 0;
                                                    if ( !v142 )
                                                      goto LABEL_414;
                                                    v10 = (*v142)-- == 1;
                                                    if ( !v10 )
                                                    {
LABEL_409:
                                                      if ( !v143 )
                                                        goto LABEL_414;
                                                      goto LABEL_412;
                                                    }
                                                    goto LABEL_387;
                                                  }
                                                  v159 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                  v160 = v226;
                                                  if ( v226 )
                                                    ++*v226;
                                                  v161 = v6[20];
                                                  if ( v161 )
                                                  {
                                                    ++*(_DWORD *)v161;
                                                    if ( !v160 )
                                                    {
                                                      v162 = 0;
LABEL_440:
                                                      v10 = (*(_DWORD *)v161)-- == 1;
                                                      if ( v10 )
                                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v161 + 8) + 48LL))(v161);
LABEL_442:
                                                      v163 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
                                                      if ( v228 )
                                                        ++*v228;
                                                      v21 = 1;
                                                      v164 = v163(1, 1);
                                                      v18 = 0;
                                                      v165 = (_DWORD *)v159(0, v162, 1, 0, v164, 0);
                                                      if ( v165 )
                                                      {
                                                        v166 = v230;
                                                        v230 = v165;
                                                        if ( v166 )
                                                        {
                                                          v10 = (*v166)-- == 1;
                                                          if ( v10 )
                                                            (*(void (**)(void))(*((_QWORD *)v166 + 1) + 48LL))();
                                                          goto LABEL_453;
                                                        }
                                                        v167 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_1800DEEA0 + 64);
LABEL_454:
                                                        ++*v165;
                                                        v168 = (_DWORD *)v6[7];
                                                        if ( v168 )
                                                          goto LABEL_455;
LABEL_456:
                                                        v169 = v167(v223, 4, v165);
                                                        if ( !v169 )
                                                          goto LABEL_525;
                                                        v170 = v169;
                                                        v171 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v169);
                                                        v10 = (*(_DWORD *)v170)-- == 1;
                                                        if ( v10 )
                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v170 + 8) + 48LL))(v170);
                                                        if ( v171 == -1 )
                                                          goto LABEL_525;
                                                        if ( !v171 )
                                                        {
LABEL_461:
                                                          v172 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                                          v173 = *v6;
                                                          if ( *v6 )
                                                          {
                                                            ++*(_DWORD *)v173;
                                                            v174 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                                     v223,
                                                                     v173,
                                                                     1);
                                                            v10 = (*(_DWORD *)v173)-- == 1;
                                                            if ( v10 )
                                                            {
                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v173 + 8)
                                                                                              + 48LL))(v173);
                                                              v175 = v6[1];
                                                              if ( !v175 )
                                                                goto LABEL_464;
                                                              goto LABEL_479;
                                                            }
                                                          }
                                                          else
                                                          {
                                                            v174 = 0;
                                                          }
                                                          v175 = v6[1];
                                                          if ( !v175 )
                                                          {
LABEL_464:
                                                            v222 = 0;
                                                            if ( !v174 )
                                                              goto LABEL_490;
                                                            v10 = (*(_DWORD *)v174)-- == 1;
                                                            if ( !v10 )
                                                              goto LABEL_466;
                                                            goto LABEL_481;
                                                          }
LABEL_479:
                                                          ++*(_DWORD *)v175;
                                                          if ( !v174 )
                                                          {
                                                            v222 = 0;
LABEL_488:
                                                            v10 = (*(_DWORD *)v175)-- == 1;
                                                            if ( v10 )
                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v175 + 8)
                                                                                              + 48LL))(v175);
LABEL_490:
                                                            v179 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
                                                            v180 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                                            v181 = (_DWORD *)v6[16];
                                                            v182 = v180;
                                                            if ( v181 )
                                                            {
                                                              ++*v181;
                                                              v182 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                                            }
                                                            v183 = v227;
                                                            if ( v227 )
                                                              ++*v227;
                                                            v184 = v182(0, v183, 0xFFFFFFFFLL, 0);
                                                            v185 = (_DWORD *)v6[29];
                                                            if ( v185 )
                                                              ++*v185;
                                                            v186 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                                            v187 = v230;
                                                            if ( v230 )
                                                              ++*v230;
                                                            v188 = v186(0, v187, 0xFFFFFFFFLL, 0);
                                                            v189 = (_DWORD *)v6[30];
                                                            if ( v189 )
                                                              ++*v189;
                                                            v190 = ((__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *))v180)(
                                                                     5,
                                                                     v181,
                                                                     v184,
                                                                     v185,
                                                                     v188,
                                                                     v189);
                                                            v21 = 1;
                                                            v191 = v179(1, 1, v190);
                                                            v18 = 0;
                                                            v192 = v172(0, v222, 1, 0, v191, 0);
                                                            if ( v192 )
                                                            {
                                                              v10 = (*(_DWORD *)v192)-- == 1;
                                                              if ( v10 )
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v192 + 8)
                                                                                                + 48LL))(v192);
                                                              v18 = v230;
                                                              if ( !v230 )
                                                                goto LABEL_127;
                                                              goto LABEL_126;
                                                            }
                                                            goto LABEL_526;
                                                          }
                                                          v222 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(
                                                                   v174,
                                                                   v175);
                                                          v10 = (*(_DWORD *)v174)-- == 1;
                                                          if ( !v10 )
                                                          {
LABEL_466:
                                                            if ( !v175 )
                                                              goto LABEL_490;
                                                            goto LABEL_488;
                                                          }
LABEL_481:
                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v174 + 8) + 48LL))(v174);
                                                          if ( !v175 )
                                                            goto LABEL_490;
                                                          goto LABEL_488;
                                                        }
                                                        v176 = v226;
                                                        if ( v226 )
                                                          ++*v226;
                                                        v177 = v6[3];
                                                        if ( v177 )
                                                        {
                                                          ++*(_DWORD *)v177;
                                                          if ( !v176 )
                                                          {
                                                            v178 = 0;
LABEL_506:
                                                            v10 = (*(_DWORD *)v177)-- == 1;
                                                            if ( v10 )
                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v177 + 8)
                                                                                              + 48LL))(v177);
LABEL_508:
                                                            v193 = v6[28];
                                                            if ( v193 )
                                                              ++*(_DWORD *)v193;
                                                            v194 = v6[27];
                                                            if ( v194 && (++*(_DWORD *)v194, v178) && v193 )
                                                            {
                                                              v195 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(
                                                                       v178,
                                                                       v193,
                                                                       v194);
                                                              v10 = (*(_DWORD *)v178)-- == 1;
                                                              if ( v10 )
LABEL_517:
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v178 + 8)
                                                                                                + 48LL))(v178);
                                                            }
                                                            else
                                                            {
                                                              v195 = -1;
                                                              if ( v178 )
                                                              {
                                                                v10 = (*(_DWORD *)v178)-- == 1;
                                                                if ( v10 )
                                                                  goto LABEL_517;
                                                              }
                                                            }
                                                            if ( v193 )
                                                            {
                                                              v10 = (*(_DWORD *)v193)-- == 1;
                                                              if ( v10 )
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v193 + 8)
                                                                                                + 48LL))(v193);
                                                            }
                                                            if ( v194 )
                                                            {
                                                              v10 = (*(_DWORD *)v194)-- == 1;
                                                              if ( v10 )
                                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v194 + 8)
                                                                                                + 48LL))(v194);
                                                            }
                                                            if ( v195 )
                                                              goto LABEL_525;
                                                            v202 = v226;
                                                            if ( v226 )
                                                              ++*v226;
                                                            v203 = v6[8];
                                                            if ( v203 )
                                                            {
                                                              ++*(_DWORD *)v203;
                                                              if ( !v202 )
                                                              {
                                                                v18 = 0;
LABEL_565:
                                                                v10 = (*(_DWORD *)v203)-- == 1;
                                                                if ( v10 )
                                                                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v203 + 8)
                                                                                                  + 48LL))(v203);
LABEL_567:
                                                                if ( !v18 )
                                                                  goto LABEL_525;
                                                                v204 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
                                                                v205 = v230;
                                                                if ( v230 )
                                                                  ++*v230;
                                                                v206 = v204(v18, v205, 14);
                                                                if ( !v206 )
                                                                  goto LABEL_525;
                                                                v207 = v206;
                                                                v208 = v226;
                                                                if ( v226 )
                                                                  ++*v226;
                                                                v209 = v6[8];
                                                                if ( v209 )
                                                                {
                                                                  ++*(_DWORD *)v209;
                                                                  if ( !v208 )
                                                                  {
                                                                    v210 = -1;
                                                                    goto LABEL_583;
                                                                  }
                                                                  v210 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(
                                                                           v208,
                                                                           v209,
                                                                           v206);
                                                                  v10 = (*v208)-- == 1;
                                                                  if ( v10 )
                                                                    goto LABEL_576;
                                                                }
                                                                else
                                                                {
                                                                  v210 = -1;
                                                                  if ( !v208 )
                                                                  {
LABEL_585:
                                                                    v10 = (*(_DWORD *)v207)-- == 1;
                                                                    if ( v10 )
                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v207 + 8) + 48LL))(v207);
                                                                    if ( v210 == -1 )
                                                                      goto LABEL_525;
                                                                    v211 = v226;
                                                                    if ( v226 )
                                                                      ++*v226;
                                                                    v212 = v6[9];
                                                                    if ( v212 )
                                                                    {
                                                                      ++*(_DWORD *)v212;
                                                                      if ( !v211 )
                                                                      {
                                                                        v18 = 0;
LABEL_602:
                                                                        v10 = (*(_DWORD *)v212)-- == 1;
                                                                        if ( v10 )
                                                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v212 + 8) + 48LL))(v212);
LABEL_604:
                                                                        if ( !v18 )
                                                                          goto LABEL_525;
                                                                        v213 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
                                                                        v214 = v230;
                                                                        if ( v230 )
                                                                          ++*v230;
                                                                        v215 = v213(v18, v214, 14);
                                                                        if ( !v215 )
                                                                          goto LABEL_525;
                                                                        v216 = v215;
                                                                        v217 = v226;
                                                                        if ( v226 )
                                                                          ++*v226;
                                                                        v218 = v6[9];
                                                                        if ( v218 )
                                                                        {
                                                                          ++*(_DWORD *)v218;
                                                                          if ( !v217 )
                                                                          {
                                                                            v219 = -1;
LABEL_620:
                                                                            v10 = (*(_DWORD *)v218)-- == 1;
                                                                            if ( v10 )
                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v218 + 8) + 48LL))(v218);
LABEL_622:
                                                                            v10 = (*(_DWORD *)v216)-- == 1;
                                                                            if ( v10 )
                                                                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v216 + 8) + 48LL))(v216);
                                                                            if ( v219 == -1 )
                                                                              goto LABEL_525;
                                                                            goto LABEL_461;
                                                                          }
                                                                          v219 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(
                                                                                   v217,
                                                                                   v218,
                                                                                   v215);
                                                                          v10 = (*v217)-- == 1;
                                                                          if ( v10 )
                                                                          {
LABEL_613:
                                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v217 + 1) + 48LL))(v217);
                                                                            if ( !v218 )
                                                                              goto LABEL_622;
                                                                            goto LABEL_620;
                                                                          }
                                                                        }
                                                                        else
                                                                        {
                                                                          v219 = -1;
                                                                          if ( !v217 )
                                                                            goto LABEL_622;
                                                                          v10 = (*v217)-- == 1;
                                                                          if ( v10 )
                                                                            goto LABEL_613;
                                                                        }
                                                                        if ( !v218 )
                                                                          goto LABEL_622;
                                                                        goto LABEL_620;
                                                                      }
                                                                      v18 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                                                        v211,
                                                                                        v212);
                                                                      v10 = (*v211)-- == 1;
                                                                      if ( v10 )
                                                                        goto LABEL_593;
LABEL_597:
                                                                      if ( !v212 )
                                                                        goto LABEL_604;
                                                                      goto LABEL_602;
                                                                    }
                                                                    v18 = 0;
                                                                    if ( v211 )
                                                                    {
                                                                      v10 = (*v211)-- == 1;
                                                                      if ( v10 )
                                                                      {
LABEL_593:
                                                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v211 + 1) + 48LL))(v211);
                                                                        if ( !v212 )
                                                                          goto LABEL_604;
                                                                        goto LABEL_602;
                                                                      }
                                                                      goto LABEL_597;
                                                                    }
LABEL_599:
                                                                    v21 = 1;
                                                                    v47 = v226;
                                                                    if ( v226 )
                                                                      goto LABEL_110;
LABEL_527:
                                                                    v48 = v227;
                                                                    if ( !v227 )
                                                                      goto LABEL_530;
                                                                    goto LABEL_528;
                                                                  }
                                                                  v10 = (*v208)-- == 1;
                                                                  if ( v10 )
                                                                  {
LABEL_576:
                                                                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v208 + 1) + 48LL))(v208);
                                                                    if ( !v209 )
                                                                      goto LABEL_585;
LABEL_583:
                                                                    v10 = (*(_DWORD *)v209)-- == 1;
                                                                    if ( v10 )
                                                                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v209 + 8) + 48LL))(v209);
                                                                    goto LABEL_585;
                                                                  }
                                                                }
                                                                if ( !v209 )
                                                                  goto LABEL_585;
                                                                goto LABEL_583;
                                                              }
                                                              v18 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                                                v202,
                                                                                v203);
                                                              v10 = (*v202)-- == 1;
                                                              if ( v10 )
                                                                goto LABEL_558;
                                                            }
                                                            else
                                                            {
                                                              v18 = 0;
                                                              if ( !v202 )
                                                                goto LABEL_599;
                                                              v10 = (*v202)-- == 1;
                                                              if ( v10 )
                                                              {
LABEL_558:
                                                                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v202 + 1)
                                                                                                 + 48LL))(v202);
                                                                if ( !v203 )
                                                                  goto LABEL_567;
                                                                goto LABEL_565;
                                                              }
                                                            }
                                                            if ( !v203 )
                                                              goto LABEL_567;
                                                            goto LABEL_565;
                                                          }
                                                          v178 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                                   v176,
                                                                   v177);
                                                          v10 = (*v176)-- == 1;
                                                          if ( v10 )
                                                          {
LABEL_475:
                                                            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v176 + 1)
                                                                                             + 48LL))(v176);
                                                            if ( !v177 )
                                                              goto LABEL_508;
                                                            goto LABEL_506;
                                                          }
                                                        }
                                                        else
                                                        {
                                                          v178 = 0;
                                                          if ( !v176 )
                                                            goto LABEL_508;
                                                          v10 = (*v176)-- == 1;
                                                          if ( v10 )
                                                            goto LABEL_475;
                                                        }
                                                        if ( !v177 )
                                                          goto LABEL_508;
                                                        goto LABEL_506;
                                                      }
LABEL_526:
                                                      v47 = v226;
                                                      if ( v226 )
                                                        goto LABEL_110;
                                                      goto LABEL_527;
                                                    }
                                                    v162 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                             v160,
                                                             v161);
                                                    v10 = (*v160)-- == 1;
                                                    if ( v10 )
                                                    {
LABEL_433:
                                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v160 + 1) + 48LL))(v160);
                                                      if ( !v161 )
                                                        goto LABEL_442;
                                                      goto LABEL_440;
                                                    }
                                                  }
                                                  else
                                                  {
                                                    v162 = 0;
                                                    if ( !v160 )
                                                      goto LABEL_442;
                                                    v10 = (*v160)-- == 1;
                                                    if ( v10 )
                                                      goto LABEL_433;
                                                  }
                                                  if ( !v161 )
                                                    goto LABEL_442;
                                                  goto LABEL_440;
                                                }
                                                v102 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                                         v100,
                                                         v101);
                                                v10 = (*v100)-- == 1;
                                                if ( v10 )
                                                {
LABEL_303:
                                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v100 + 1) + 48LL))(v100);
                                                  if ( !v101 )
                                                    goto LABEL_318;
                                                  goto LABEL_316;
                                                }
                                              }
                                              else
                                              {
                                                v102 = 0;
                                                if ( !v100 )
                                                  goto LABEL_318;
                                                v10 = (*v100)-- == 1;
                                                if ( v10 )
                                                  goto LABEL_303;
                                              }
                                              if ( !v101 )
                                                goto LABEL_318;
                                              goto LABEL_316;
                                            }
                                            v38 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                                            v96 = *v6;
                                            if ( *v6 )
                                            {
                                              ++*(_DWORD *)v96;
                                              v97 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                                      v223,
                                                      v96,
                                                      1);
                                              v10 = (*(_DWORD *)v96)-- == 1;
                                              if ( v10 )
                                              {
                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v96 + 8) + 48LL))(v96);
                                                v98 = v6[1];
                                                if ( !v98 )
                                                  goto LABEL_293;
                                                goto LABEL_307;
                                              }
                                            }
                                            else
                                            {
                                              v97 = 0;
                                            }
                                            v98 = v6[1];
                                            if ( !v98 )
                                            {
LABEL_293:
                                              v42 = 0;
                                              if ( !v97 )
                                                goto LABEL_422;
                                              v10 = (*(_DWORD *)v97)-- == 1;
                                              if ( !v10 )
                                                goto LABEL_295;
                                              goto LABEL_309;
                                            }
LABEL_307:
                                            ++*(_DWORD *)v98;
                                            if ( !v97 )
                                            {
                                              v42 = 0;
LABEL_420:
                                              v10 = (*(_DWORD *)v98)-- == 1;
                                              if ( v10 )
                                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v98 + 8) + 48LL))(v98);
LABEL_422:
                                              v49 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
                                              v50 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
                                              v51 = (_DWORD *)v6[16];
                                              v157 = (__int64 (__fastcall *)(_QWORD, _DWORD *, __int64, _QWORD))v50;
                                              if ( v51 )
                                              {
                                                ++*v51;
                                                v157 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                              }
                                              v158 = v227;
                                              if ( v227 )
                                                ++*v227;
                                              v54 = v157(0, v158, 0xFFFFFFFFLL, 0);
                                              v55 = (_DWORD *)v6[17];
                                              if ( !v55 )
                                                goto LABEL_122;
                                              goto LABEL_121;
                                            }
                                            v42 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(
                                                    v97,
                                                    v98);
                                            v10 = (*(_DWORD *)v97)-- == 1;
                                            if ( !v10 )
                                            {
LABEL_295:
                                              if ( !v98 )
                                                goto LABEL_422;
                                              goto LABEL_420;
                                            }
LABEL_309:
                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
                                            if ( !v98 )
                                              goto LABEL_422;
                                            goto LABEL_420;
                                          }
                                          v85 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(
                                                  v83,
                                                  v84);
                                          v10 = (*(_DWORD *)v83)-- == 1;
                                          if ( v10 )
                                          {
LABEL_262:
                                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v83 + 8) + 48LL))(v83);
                                            if ( !v84 )
                                              goto LABEL_271;
                                            goto LABEL_269;
                                          }
                                        }
                                        else
                                        {
                                          v85 = 0;
                                          if ( !v83 )
                                            goto LABEL_271;
                                          v10 = (*(_DWORD *)v83)-- == 1;
                                          if ( v10 )
                                            goto LABEL_262;
                                        }
                                        if ( !v84 )
                                          goto LABEL_271;
                                        goto LABEL_269;
                                      }
                                      v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                              v81,
                                              v82);
                                      v10 = (*v81)-- == 1;
                                      if ( v10 )
                                      {
LABEL_250:
                                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v81 + 1) + 48LL))(v81);
                                        if ( !v82 )
                                          goto LABEL_259;
                                        goto LABEL_257;
                                      }
                                    }
                                    else
                                    {
                                      v83 = 0;
                                      if ( !v81 )
                                        goto LABEL_259;
                                      v10 = (*v81)-- == 1;
                                      if ( v10 )
                                        goto LABEL_250;
                                    }
                                    if ( !v82 )
                                      goto LABEL_259;
                                    goto LABEL_257;
                                  }
                                  v233 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v78, v79);
                                  v10 = (*(_DWORD *)v78)-- == 1;
                                  if ( v10 )
                                  {
LABEL_234:
                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v78 + 8) + 48LL))(v78);
                                    if ( !v79 )
                                      goto LABEL_243;
                                    goto LABEL_241;
                                  }
                                }
                                else
                                {
                                  v233 = 0;
                                  if ( !v78 )
                                    goto LABEL_243;
                                  v10 = (*(_DWORD *)v78)-- == 1;
                                  if ( v10 )
                                    goto LABEL_234;
                                }
                                if ( !v79 )
                                  goto LABEL_243;
                                goto LABEL_241;
                              }
                              v78 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v76, v77);
                              v10 = (*v76)-- == 1;
                              if ( v10 )
                              {
LABEL_222:
                                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v76 + 1) + 48LL))(v76);
                                if ( !v77 )
                                  goto LABEL_231;
                                goto LABEL_229;
                              }
                            }
                            else
                            {
                              v78 = 0;
                              if ( !v76 )
                                goto LABEL_231;
                              v10 = (*v76)-- == 1;
                              if ( v10 )
                                goto LABEL_222;
                            }
                            if ( !v77 )
                              goto LABEL_231;
                            goto LABEL_229;
                          }
                          v234 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v71, v72);
                          v10 = (*(_DWORD *)v71)-- == 1;
                          if ( v10 )
                          {
LABEL_202:
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v71 + 8) + 48LL))(v71);
                            if ( !v72 )
                              goto LABEL_211;
                            goto LABEL_209;
                          }
                        }
                        else
                        {
                          v234 = 0;
                          if ( !v71 )
                            goto LABEL_211;
                          v10 = (*(_DWORD *)v71)-- == 1;
                          if ( v10 )
                            goto LABEL_202;
                        }
                        if ( !v72 )
                          goto LABEL_211;
                        goto LABEL_209;
                      }
                      v71 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v69, v70);
                      v10 = (*v69)-- == 1;
                      if ( v10 )
                      {
LABEL_190:
                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v69 + 1) + 48LL))(v69);
                        if ( !v70 )
                          goto LABEL_199;
                        goto LABEL_197;
                      }
                    }
                    else
                    {
                      v71 = 0;
                      if ( !v69 )
                        goto LABEL_199;
                      v10 = (*v69)-- == 1;
                      if ( v10 )
                        goto LABEL_190;
                    }
                    if ( !v70 )
                      goto LABEL_199;
                    goto LABEL_197;
                  }
                  v235 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v66, v67);
                  v10 = (*(_DWORD *)v66)-- == 1;
                  if ( v10 )
                  {
LABEL_174:
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
                    if ( !v67 )
                      goto LABEL_183;
                    goto LABEL_181;
                  }
                }
                else
                {
                  v235 = 0;
                  if ( !v66 )
                    goto LABEL_183;
                  v10 = (*(_DWORD *)v66)-- == 1;
                  if ( v10 )
                    goto LABEL_174;
                }
                if ( !v67 )
                  goto LABEL_183;
                goto LABEL_181;
              }
              v66 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v64, v65);
              v10 = (*v64)-- == 1;
              if ( v10 )
              {
LABEL_162:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v64 + 1) + 48LL))(v64);
                if ( !v65 )
                  goto LABEL_171;
                goto LABEL_169;
              }
            }
            else
            {
              v66 = 0;
              if ( !v64 )
                goto LABEL_171;
              v10 = (*v64)-- == 1;
              if ( v10 )
                goto LABEL_162;
            }
            if ( !v65 )
              goto LABEL_171;
            goto LABEL_169;
          }
          v236 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v61, v62);
          v10 = (*(_DWORD *)v61)-- == 1;
          if ( v10 )
          {
LABEL_146:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
            if ( !v62 )
              goto LABEL_155;
            goto LABEL_153;
          }
        }
        else
        {
          v236 = 0;
          if ( !v61 )
            goto LABEL_155;
          v10 = (*(_DWORD *)v61)-- == 1;
          if ( v10 )
            goto LABEL_146;
        }
        if ( !v62 )
          goto LABEL_155;
        goto LABEL_153;
      }
      v61 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v59, v60);
      v10 = (*v59)-- == 1;
      if ( v10 )
      {
LABEL_134:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v59 + 1) + 48LL))(v59);
        if ( !v60 )
          goto LABEL_143;
        goto LABEL_141;
      }
    }
    else
    {
      v61 = 0;
      if ( !v59 )
        goto LABEL_143;
      v10 = (*v59)-- == 1;
      if ( v10 )
        goto LABEL_134;
    }
    if ( !v60 )
      goto LABEL_143;
    goto LABEL_141;
  }
LABEL_109:
  v18 = 0;
  v47 = v226;
  if ( !v226 )
    goto LABEL_527;
LABEL_110:
  v10 = (*v47)-- == 1;
  if ( !v10 )
    goto LABEL_527;
  (*(void (**)(void))(*((_QWORD *)v47 + 1) + 48LL))();
  v48 = v227;
  if ( !v227 )
    goto LABEL_530;
LABEL_528:
  v10 = (*v48)-- == 1;
  if ( v10 )
    (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
LABEL_530:
  v196 = v228;
  if ( v228 )
  {
    v10 = (*v228)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v196 + 1) + 48LL))();
  }
  v197 = v229;
  if ( v229 )
  {
    v10 = (*v229)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v197 + 1) + 48LL))();
  }
  v198 = v230;
  if ( v230 )
  {
    v10 = (*v230)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v198 + 1) + 48LL))();
  }
  v199 = v231;
  if ( v231 && (v10 = *v231 == 1, --*v231, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v199 + 1) + 48LL))();
    v200 = v232;
    if ( !v232 )
      goto LABEL_543;
  }
  else
  {
    v200 = v232;
    if ( !v232 )
      goto LABEL_543;
  }
  v10 = (*(_DWORD *)v200)-- == 1;
  if ( v10 )
  {
    (*(void (**)(void))(*(_QWORD *)(v200 + 8) + 48LL))();
    if ( v21 == 1 )
      goto LABEL_544;
    goto LABEL_550;
  }
LABEL_543:
  if ( v21 == 1 )
  {
LABEL_544:
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
LABEL_550:
  if ( v18 )
    return v18;
  v18 = *(_DWORD **)(qword_1800DEEA0 + 224);
  if ( v18 )
  {
    ++*v18;
    return v18;
  }
  return 0;
}


// 0x180018f30 MergingLogic__start_card_master_step_sequence

void *__fastcall MergingLogic__start_card_master_step_sequence(void *frame, void *args)
{
  _QWORD *v4; // r14
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rbx
  __int64 v7; // rdi
  __int64 v8; // rsi
  bool v9; // zf
  __int64 v10; // rdi
  __int64 (__fastcall *v11)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v12; // rbp
  __int64 v13; // rbx
  __int64 (__fastcall *v14)(__int64, __int64); // rax
  __int64 v15; // rax
  __int64 v16; // rax
  __int64 v17; // rbx
  int v18; // ebp
  int v19; // r15d
  _DWORD *v20; // rsi
  _DWORD *v21; // rcx
  _DWORD *v22; // rcx
  _DWORD *v24; // rbx
  __int64 v25; // rdi
  __int64 v26; // rsi
  __int64 v27; // rbx
  __int64 v28; // rdi
  int v29; // ebp
  __int64 (__fastcall *v30)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v31; // rbx
  __int64 v32; // rsi
  __int64 v33; // rdi
  _BYTE v34[8]; // [rsp+30h] [rbp-68h] BYREF
  __int64 v35; // [rsp+38h] [rbp-60h]
  _QWORD *v36; // [rsp+48h] [rbp-50h]
  _DWORD *v37; // [rsp+50h] [rbp-48h] BYREF
  _DWORD *v38; // [rsp+58h] [rbp-40h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v34, 0, 48);
  v35 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v36 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v34, args, 2, &v37) )
    return 0;
  v6 = v37;
  if ( v37 )
    ++*v37;
  v7 = v4[4];
  if ( !v7 )
  {
    v8 = 0;
    if ( !v6 )
      goto LABEL_15;
    v9 = (*v6)-- == 1;
    if ( v9 )
    {
LABEL_9:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v6 + 1) + 48LL))(v6);
      if ( !v7 )
      {
LABEL_15:
        v10 = v4[5];
        if ( !v10 )
          goto LABEL_17;
        goto LABEL_16;
      }
      goto LABEL_14;
    }
LABEL_13:
    if ( !v7 )
      goto LABEL_15;
LABEL_14:
    v9 = (*(_DWORD *)v7)-- == 1;
    if ( !v9 )
      goto LABEL_15;
    goto LABEL_45;
  }
  ++*(_DWORD *)v7;
  if ( v6 )
  {
    v8 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v6, v7);
    v9 = (*v6)-- == 1;
    if ( v9 )
      goto LABEL_9;
    goto LABEL_13;
  }
  v8 = 0;
  v9 = (*(_DWORD *)v7)-- == 1;
  if ( !v9 )
    goto LABEL_15;
LABEL_45:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v7 + 8) + 48LL))(v7);
  v10 = v4[5];
  if ( v10 )
LABEL_16:
    ++*(_DWORD *)v10;
LABEL_17:
  v11 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v12 = v4[3];
  if ( v12 )
  {
    ++*(_DWORD *)v12;
    v13 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v34, v12, 1);
    v9 = (*(_DWORD *)v12)-- == 1;
    if ( v9 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  }
  else
  {
    v13 = 0;
  }
  v14 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
  if ( v38 )
    ++*v38;
  v15 = v14(1, 1);
  v16 = v11(0, v13, 1, 0, v15, 0);
  v17 = v16;
  if ( v8 && v10 && v16 )
  {
    v18 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(v8, v10, v16);
    v9 = (*(_DWORD *)v8)-- == 1;
    if ( v9 )
LABEL_30:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
  }
  else
  {
    v18 = -1;
    if ( v8 )
    {
      v9 = (*(_DWORD *)v8)-- == 1;
      if ( v9 )
        goto LABEL_30;
    }
  }
  if ( v10 && (v9 = *(_DWORD *)v10 == 1, --*(_DWORD *)v10, v9) )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
    if ( !v17 )
    {
LABEL_35:
      v19 = 1;
      if ( v18 )
        goto LABEL_36;
LABEL_50:
      v24 = v37;
      if ( v37 )
        ++*v37;
      v25 = v4[4];
      if ( v25 )
      {
        ++*(_DWORD *)v25;
        if ( !v24 )
        {
          v26 = 0;
          v9 = (*(_DWORD *)v25)-- == 1;
          if ( !v9 )
            goto LABEL_68;
LABEL_67:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v25 + 8) + 48LL))(v25);
          goto LABEL_68;
        }
        v26 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v24, v25);
        v9 = (*v24)-- == 1;
        if ( v9 )
          goto LABEL_55;
      }
      else
      {
        v26 = 0;
        if ( !v24 )
          goto LABEL_68;
        v9 = (*v24)-- == 1;
        if ( v9 )
        {
LABEL_55:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v24 + 1) + 48LL))(v24);
          if ( !v25 )
          {
LABEL_68:
            v27 = v4[7];
            if ( v27 )
              ++*(_DWORD *)v27;
            v28 = v4[6];
            if ( v28 && (++*(_DWORD *)v28, v26) && v27 )
            {
              v29 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(v26, v27, v28);
              v9 = (*(_DWORD *)v26)-- == 1;
              if ( v9 )
LABEL_77:
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
            }
            else
            {
              v29 = -1;
              if ( v26 )
              {
                v9 = (*(_DWORD *)v26)-- == 1;
                if ( v9 )
                  goto LABEL_77;
              }
            }
            if ( v27 )
            {
              v9 = (*(_DWORD *)v27)-- == 1;
              if ( v9 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
            }
            if ( v28 )
            {
              v9 = (*(_DWORD *)v28)-- == 1;
              if ( v9 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
            }
            if ( v29 )
            {
              v20 = 0;
              v21 = v37;
              if ( !v37 )
                goto LABEL_38;
              goto LABEL_37;
            }
            v30 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 48);
            v31 = v37;
            if ( v37 )
              ++*v37;
            v32 = v4[8];
            if ( v32 )
            {
              ++*(_DWORD *)v32;
              if ( !v31 )
              {
                v33 = 0;
LABEL_101:
                v9 = (*(_DWORD *)v32)-- == 1;
                if ( v9 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
LABEL_103:
                v20 = (_DWORD *)v30(0, v33, 0, 0, 0, 0);
                v19 = 2 - (v20 == 0);
                v21 = v37;
                if ( !v37 )
                  goto LABEL_38;
                goto LABEL_37;
              }
              v33 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v31, v32);
              v9 = (*v31)-- == 1;
              if ( v9 )
              {
LABEL_92:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v31 + 1) + 48LL))(v31);
                if ( !v32 )
                  goto LABEL_103;
                goto LABEL_101;
              }
            }
            else
            {
              v33 = 0;
              if ( !v31 )
                goto LABEL_103;
              v9 = (*v31)-- == 1;
              if ( v9 )
                goto LABEL_92;
            }
            if ( !v32 )
              goto LABEL_103;
            goto LABEL_101;
          }
          goto LABEL_66;
        }
      }
      if ( !v25 )
        goto LABEL_68;
LABEL_66:
      v9 = (*(_DWORD *)v25)-- == 1;
      if ( !v9 )
        goto LABEL_68;
      goto LABEL_67;
    }
  }
  else if ( !v17 )
  {
    goto LABEL_35;
  }
  v9 = (*(_DWORD *)v17)-- == 1;
  if ( !v9 )
    goto LABEL_35;
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
  v19 = 1;
  if ( !v18 )
    goto LABEL_50;
LABEL_36:
  v20 = 0;
  v21 = v37;
  if ( !v37 )
    goto LABEL_38;
LABEL_37:
  v9 = (*v21)-- == 1;
  if ( v9 )
  {
    (*(void (**)(void))(*((_QWORD *)v21 + 1) + 48LL))();
    v22 = v38;
    if ( !v38 )
      goto LABEL_40;
    goto LABEL_39;
  }
LABEL_38:
  v22 = v38;
  if ( !v38 )
    goto LABEL_40;
LABEL_39:
  v9 = (*v22)-- == 1;
  if ( v9 )
  {
    (*(void (**)(void))(*((_QWORD *)v22 + 1) + 48LL))();
    if ( v19 == 1 )
      goto LABEL_41;
    goto LABEL_60;
  }
LABEL_40:
  if ( v19 == 1 )
  {
LABEL_41:
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
LABEL_60:
  if ( v20 )
    return v20;
  v20 = *(_DWORD **)(qword_1800DEEA0 + 224);
  if ( v20 )
  {
    ++*v20;
    return v20;
  }
  return 0;
}


// 0x1800193f0 MergingLogic__queue_next_card_master_step

void *__fastcall MergingLogic__queue_next_card_master_step(void *frame, void *args)
{
  __int64 v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 *v6; // r15
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v8; // rsi
  __int64 v9; // r13
  bool v10; // zf
  __int64 (__fastcall *v11)(__int64, __int64, __int64, _DWORD *, __int64); // rdi
  _DWORD *v12; // rbp
  __int64 v13; // rbx
  __int64 v14; // rsi
  _DWORD *v15; // rbx
  __int64 v16; // rax
  int v17; // r14d
  __int64 v18; // rax
  __int64 v19; // rax
  _DWORD *v20; // rcx
  __int64 (__fastcall *v21)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v22; // rsi
  __int64 v23; // r13
  __int64 (__fastcall *v24)(__int64, __int64, __int64); // rdi
  _DWORD *v25; // rbp
  __int64 v26; // rbx
  __int64 v27; // rsi
  _DWORD *v28; // r9
  _DWORD *v29; // rax
  __int64 v30; // rax
  __int64 v31; // rax
  _DWORD *v32; // rcx
  __int64 v33; // rax
  __int64 (__fastcall *v34)(_BYTE *, _QWORD, _DWORD *, __int64); // r12
  _DWORD *v35; // rsi
  __int64 (__fastcall *v36)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v37; // rbx
  __int64 v38; // rdi
  __int64 (__fastcall *v39)(__int64, __int64); // rax
  __int64 v40; // rax
  __int64 v41; // rax
  __int64 v42; // rax
  __int64 v43; // rsi
  int v44; // edi
  _DWORD *v45; // rbx
  _DWORD *v46; // rsi
  __int64 v47; // rdi
  _DWORD *v48; // rcx
  _DWORD *v49; // rbx
  __int64 v50; // rsi
  __int64 v51; // rdi
  __int64 v52; // rsi
  __int64 (__fastcall *v53)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v54; // rcx
  _DWORD *v55; // rdx
  __int64 v56; // rax
  __int64 v57; // rbx
  int v58; // ebp
  __int64 (__fastcall *v59)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v60; // rcx
  _DWORD *v61; // rdx
  __int64 (__fastcall *v62)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v63; // rdi
  __int64 v64; // r13
  __int64 (__fastcall *v65)(__int64, __int64, _DWORD *, __int64); // rsi
  _DWORD *v66; // rdi
  __int64 v67; // rbp
  __int64 v68; // rbx
  __int64 v69; // rax
  __int64 v70; // rax
  __int64 v71; // rsi
  int v72; // edi
  __int64 (__fastcall *v73)(_QWORD, __int64, __int64, __int64, __int64, __int64); // r13
  _DWORD *v74; // rbx
  __int64 v75; // rdi
  __int64 v76; // rsi
  __int64 v77; // rdi
  __int64 v78; // r12
  __int64 (__fastcall *v79)(__int64, __int64); // rax
  __int64 v80; // rdi
  __int64 (__fastcall *v81)(__int64, __int64); // rax
  _DWORD *v82; // r8
  _DWORD *v83; // r9
  __int64 v84; // rax
  __int64 v85; // rax
  __int64 v86; // rsi
  int v87; // edi
  __int64 (__fastcall *v88)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v89; // rsi
  __int64 v90; // rdi
  __int64 v91; // rsi
  __int64 (__fastcall *v92)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *); // rdi
  _DWORD *v93; // r12
  _DWORD *v94; // rbp
  __int64 v95; // rsi
  __int64 v96; // rbx
  __int64 v97; // r13
  _DWORD *v98; // rsi
  __int64 (__fastcall *v99)(_QWORD, __int64, __int64, _QWORD); // rdi
  _DWORD *v100; // r14
  __int64 v101; // rbx
  __int64 v102; // rbp
  __int64 v103; // rax
  _DWORD *v104; // rcx
  __int64 v105; // rax
  __int64 v106; // rax
  __int64 v107; // rax
  __int64 (__fastcall *v108)(__int64, __int64, _DWORD *, __int64); // rsi
  _DWORD *v109; // rdi
  __int64 v110; // rbp
  __int64 v111; // rbx
  __int64 v112; // rax
  __int64 v113; // rax
  __int64 v114; // rsi
  int v115; // edi
  __int64 (__fastcall *v116)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v117; // rbx
  __int64 v118; // rdi
  __int64 v119; // rsi
  _DWORD *v120; // rbx
  __int64 v121; // rdi
  __int64 v122; // rsi
  _DWORD *v123; // rax
  _DWORD *v124; // rcx
  _DWORD *v125; // rcx
  _DWORD *v126; // rcx
  _DWORD *v127; // rcx
  void *result; // rax
  __int64 v129; // rdi
  __int64 v130; // rax
  __int64 v131; // rbx
  int v132; // ebp
  _DWORD *v133; // rbx
  __int64 v134; // rdi
  __int64 v135; // rsi
  __int64 v136; // rbx
  __int64 v137; // rdi
  int v138; // ebp
  __int64 (__fastcall *v139)(__int64, __int64); // rax
  __int64 v140; // rax
  __int64 v141; // rax
  void *v142; // [rsp+38h] [rbp-B0h]
  _BYTE v143[8]; // [rsp+40h] [rbp-A8h] BYREF
  __int64 v144; // [rsp+48h] [rbp-A0h]
  __int64 v145; // [rsp+58h] [rbp-90h]
  _DWORD *v146; // [rsp+60h] [rbp-88h] BYREF
  _DWORD *v147; // [rsp+68h] [rbp-80h]
  _DWORD *v148; // [rsp+70h] [rbp-78h]
  _DWORD *v149; // [rsp+78h] [rbp-70h]
  __int64 v150; // [rsp+88h] [rbp-60h]
  __int64 (__fastcall *v151)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *); // [rsp+90h] [rbp-58h]
  __int64 (__fastcall *v152)(__int64, __int64, __int64); // [rsp+98h] [rbp-50h]
  __int64 (__fastcall *v153)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+A0h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v143, 0, 64);
  v144 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v145 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v143, args, 1, &v146) )
    return 0;
  v6 = (__int64 *)(v4 + 24);
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v8 = *v6;
  if ( *v6 )
  {
    ++*(_DWORD *)v8;
    v9 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v8, 1);
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
  }
  else
  {
    v9 = 0;
  }
  v11 = *(__int64 (__fastcall **)(__int64, __int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
  v12 = v146;
  if ( v146 )
    ++*v146;
  v13 = v6[1];
  if ( !v13 )
  {
    v14 = 0;
    if ( !v12 )
      goto LABEL_19;
    v10 = (*v12)-- == 1;
    if ( v10 )
    {
LABEL_13:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v12 + 1) + 48LL))(v12);
      if ( !v13 )
      {
LABEL_19:
        v15 = (_DWORD *)v6[2];
        if ( !v15 )
          goto LABEL_21;
        goto LABEL_20;
      }
      goto LABEL_18;
    }
LABEL_17:
    if ( !v13 )
      goto LABEL_19;
LABEL_18:
    v10 = (*(_DWORD *)v13)-- == 1;
    if ( !v10 )
      goto LABEL_19;
    goto LABEL_29;
  }
  ++*(_DWORD *)v13;
  if ( v12 )
  {
    v14 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v12, v13);
    v10 = (*v12)-- == 1;
    if ( v10 )
      goto LABEL_13;
    goto LABEL_17;
  }
  v14 = 0;
  v10 = (*(_DWORD *)v13)-- == 1;
  if ( !v10 )
    goto LABEL_19;
LABEL_29:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
  v15 = (_DWORD *)v6[2];
  if ( v15 )
LABEL_20:
    ++*v15;
LABEL_21:
  v142 = 0;
  v16 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
  v17 = 1;
  v18 = v11(1, 3, v14, v15, v16);
  v19 = v7(0, v9, 1, 0, v18, 0);
  if ( !v19 )
    goto LABEL_247;
  v20 = v147;
  v147 = (_DWORD *)v19;
  if ( v20 )
  {
    v10 = (*v20)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v20 + 1) + 48LL))();
  }
  v21 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v22 = *v6;
  if ( *v6 )
  {
    ++*(_DWORD *)v22;
    v23 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v22, 1);
    v10 = (*(_DWORD *)v22)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
  }
  else
  {
    v23 = 0;
  }
  v24 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v25 = v146;
  if ( v146 )
    ++*v146;
  v26 = v6[1];
  if ( !v26 )
  {
    v27 = 0;
    if ( !v25 )
      goto LABEL_43;
    v10 = (*v25)-- == 1;
    if ( v10 )
    {
LABEL_37:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v25 + 1) + 48LL))(v25);
      if ( !v26 )
      {
LABEL_43:
        v28 = (_DWORD *)v6[3];
        if ( !v28 )
          goto LABEL_45;
        goto LABEL_44;
      }
      goto LABEL_42;
    }
LABEL_41:
    if ( !v26 )
      goto LABEL_43;
LABEL_42:
    v10 = (*(_DWORD *)v26)-- == 1;
    if ( !v10 )
      goto LABEL_43;
    goto LABEL_234;
  }
  ++*(_DWORD *)v26;
  if ( v25 )
  {
    v27 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v25, v26);
    v10 = (*v25)-- == 1;
    if ( v10 )
      goto LABEL_37;
    goto LABEL_41;
  }
  v27 = 0;
  v10 = (*(_DWORD *)v26)-- == 1;
  if ( !v10 )
    goto LABEL_43;
LABEL_234:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
  v28 = (_DWORD *)v6[3];
  if ( v28 )
LABEL_44:
    ++*v28;
LABEL_45:
  v29 = (_DWORD *)v6[4];
  if ( v29 )
    ++*v29;
  v17 = 1;
  v30 = v24(1, 3, v27);
  v142 = 0;
  v31 = v21(0, v23, 1, 0, v30, 0);
  if ( !v31 )
  {
LABEL_247:
    v124 = v146;
    if ( v146 )
    {
LABEL_248:
      v10 = (*v124)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v124 + 1) + 48LL))();
    }
    goto LABEL_250;
  }
  v32 = v148;
  v148 = (_DWORD *)v31;
  if ( v32 )
  {
    v10 = (*v32)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v32 + 1) + 48LL))();
  }
  v142 = 0;
  while ( 1 )
  {
    v33 = qword_1800DEEA0;
    v34 = *(__int64 (__fastcall **)(_BYTE *, _QWORD, _DWORD *, __int64))(qword_1800DEEA0 + 64);
    v35 = v148;
    if ( v148 )
    {
      ++*v148;
      v33 = qword_1800DEEA0;
    }
    v36 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v33 + 48);
    v37 = v6[5];
    if ( v37 )
    {
      ++*(_DWORD *)v37;
      v38 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v37, 1);
      v10 = (*(_DWORD *)v37)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
    }
    else
    {
      v38 = 0;
    }
    v39 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v147 )
      ++*v147;
    v17 = 1;
    v40 = v39(1, 1);
    v41 = v36(0, v38, 1, 0, v40, 0);
    v42 = v34(v143, 0, v35, v41);
    if ( !v42 )
      goto LABEL_247;
    v43 = v42;
    v44 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42);
    v10 = (*(_DWORD *)v43)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v43 + 8) + 48LL))(v43);
    if ( v44 == -1 )
      goto LABEL_247;
    if ( !v44 )
      break;
    v45 = v147;
    if ( v147 )
      ++*v147;
    v46 = v148;
    if ( !v148 )
    {
      v47 = 0;
      if ( !v45 )
        goto LABEL_247;
      v10 = (*v45)-- == 1;
      if ( !v10 )
      {
LABEL_74:
        if ( !v46 )
          goto LABEL_77;
LABEL_75:
        v10 = (*v46)-- == 1;
        if ( !v10 )
          goto LABEL_77;
LABEL_76:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v46 + 1) + 48LL))(v46);
        goto LABEL_77;
      }
      goto LABEL_70;
    }
    ++*v148;
    if ( v45 )
    {
      v47 = (*(__int64 (__fastcall **)(_DWORD *, _DWORD *))(qword_1800DEEA0 + 392))(v45, v46);
      v10 = (*v45)-- == 1;
      if ( !v10 )
        goto LABEL_74;
LABEL_70:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v45 + 1) + 48LL))(v45);
      if ( v46 )
        goto LABEL_75;
      goto LABEL_77;
    }
    v47 = 0;
    v10 = (*v46)-- == 1;
    if ( v10 )
      goto LABEL_76;
LABEL_77:
    if ( !v47 )
      goto LABEL_247;
    v48 = v149;
    v149 = (_DWORD *)v47;
    if ( v48 )
    {
      v10 = (*v48)-- == 1;
      if ( v10 )
        (*(void (**)(void))(*((_QWORD *)v48 + 1) + 48LL))();
    }
    v49 = v146;
    if ( v146 )
      ++*v146;
    v50 = v6[1];
    if ( !v50 )
    {
      v51 = 0;
      if ( !v49 )
        goto LABEL_92;
      v10 = (*v49)-- == 1;
      if ( !v10 )
        goto LABEL_90;
LABEL_86:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v49 + 1) + 48LL))(v49);
      if ( !v50 )
        goto LABEL_92;
LABEL_91:
      v10 = (*(_DWORD *)v50)-- == 1;
      if ( !v10 )
        goto LABEL_92;
      goto LABEL_144;
    }
    ++*(_DWORD *)v50;
    if ( v49 )
    {
      v51 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v49, v50);
      v10 = (*v49)-- == 1;
      if ( v10 )
        goto LABEL_86;
LABEL_90:
      if ( !v50 )
        goto LABEL_92;
      goto LABEL_91;
    }
    v51 = 0;
    v10 = (*(_DWORD *)v50)-- == 1;
    if ( !v10 )
    {
LABEL_92:
      v52 = v6[3];
      if ( !v52 )
        goto LABEL_94;
LABEL_93:
      ++*(_DWORD *)v52;
      goto LABEL_94;
    }
LABEL_144:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v50 + 8) + 48LL))(v50);
    v52 = v6[3];
    if ( v52 )
      goto LABEL_93;
LABEL_94:
    v53 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
    v54 = v148;
    if ( v148 )
      ++*v148;
    v55 = (_DWORD *)v6[6];
    if ( v55 )
      ++*v55;
    v56 = v53(v54, v55, 7);
    v57 = v56;
    if ( v51 && v52 && v56 )
    {
      v58 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(v51, v52, v56);
      v10 = (*(_DWORD *)v51)-- == 1;
      if ( !v10 )
        goto LABEL_106;
    }
    else
    {
      v58 = -1;
      if ( !v51 )
        goto LABEL_106;
      v10 = (*(_DWORD *)v51)-- == 1;
      if ( !v10 )
        goto LABEL_106;
    }
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v51 + 8) + 48LL))(v51);
LABEL_106:
    if ( v52 )
    {
      v10 = (*(_DWORD *)v52)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v52 + 8) + 48LL))(v52);
    }
    if ( v57 )
    {
      v10 = (*(_DWORD *)v57)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v57 + 8) + 48LL))(v57);
    }
    if ( v58 )
      goto LABEL_247;
    v59 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
    v60 = v148;
    v61 = (_DWORD *)v6[6];
    if ( v61 )
      ++*v61;
    v148 = (_DWORD *)v59(v60, v61, 14);
    if ( !v148 )
      goto LABEL_247;
    v62 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v63 = v6[7];
    if ( v63 )
    {
      ++*(_DWORD *)v63;
      v64 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v63, 1);
      v10 = (*(_DWORD *)v63)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
    }
    else
    {
      v64 = 0;
    }
    v65 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
    v66 = v149;
    if ( v149 )
      ++*v149;
    v67 = v6[8];
    if ( v67 )
    {
      ++*(_DWORD *)v67;
      v68 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v67, 1);
      v10 = (*(_DWORD *)v67)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
    }
    else
    {
      v68 = 0;
    }
    v17 = 1;
    v69 = v65(1, 2, v66, v68);
    v70 = v62(0, v64, 1, 0, v69, 0);
    if ( !v70 )
      goto LABEL_247;
    v71 = v70;
    v72 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v70);
    v10 = (*(_DWORD *)v71)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v71 + 8) + 48LL))(v71);
    if ( v72 == -1 )
      goto LABEL_247;
    v73 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, __int64, __int64, __int64))(qword_1800DEEA0 + 48);
    if ( v72 )
    {
      v74 = v146;
      if ( v146 )
        ++*v146;
      v75 = v6[9];
      if ( v75 )
      {
        ++*(_DWORD *)v75;
        if ( !v74 )
        {
          v76 = 0;
          v10 = (*(_DWORD *)v75)-- == 1;
          if ( !v10 )
            goto LABEL_150;
          goto LABEL_204;
        }
        v76 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v74, v75);
        v10 = (*v74)-- == 1;
        if ( !v10 )
          goto LABEL_148;
      }
      else
      {
        v76 = 0;
        if ( !v74 )
          goto LABEL_150;
        v10 = (*v74)-- == 1;
        if ( !v10 )
        {
LABEL_148:
          if ( !v75 )
            goto LABEL_150;
LABEL_149:
          v10 = (*(_DWORD *)v75)-- == 1;
          if ( !v10 )
            goto LABEL_150;
LABEL_204:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v75 + 8) + 48LL))(v75);
          goto LABEL_150;
        }
      }
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v74 + 1) + 48LL))(v74);
      if ( v75 )
        goto LABEL_149;
LABEL_150:
      v79 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
      if ( v149 )
        ++*v149;
      v80 = v79(1, 1);
      v81 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
      v82 = (_DWORD *)v6[10];
      if ( v82 )
        ++*v82;
      v83 = (_DWORD *)v6[11];
      if ( v83 )
        ++*v83;
      v17 = 1;
      v84 = v81(3, 1);
      v85 = v73(0, v76, 1, 1, v80, v84);
      if ( !v85 )
        goto LABEL_247;
      v86 = v85;
      v87 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v85);
      v10 = (*(_DWORD *)v86)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v86 + 8) + 48LL))(v86);
      if ( v87 )
      {
        if ( v87 == -1 )
          goto LABEL_247;
        v123 = (_DWORD *)v6[6];
        if ( v123 )
LABEL_245:
          ++*v123;
LABEL_246:
        v142 = v123;
        v17 = 2 - (v123 == 0);
        goto LABEL_247;
      }
      v88 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v89 = v6[12];
      if ( v89 )
      {
        ++*(_DWORD *)v89;
        v90 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v89, 1);
        v10 = (*(_DWORD *)v89)-- == 1;
        if ( v10 )
        {
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v89 + 8) + 48LL))(v89);
          v91 = v6[13];
          if ( v91 )
          {
LABEL_163:
            ++*(_DWORD *)v91;
            if ( !v90 )
            {
              v150 = 0;
              v10 = (*(_DWORD *)v91)-- == 1;
              if ( !v10 )
                goto LABEL_172;
              goto LABEL_219;
            }
            v150 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v90, v91);
            v10 = (*(_DWORD *)v90)-- == 1;
            if ( !v10 )
              goto LABEL_170;
            goto LABEL_165;
          }
        }
        else
        {
          v91 = v6[13];
          if ( v91 )
            goto LABEL_163;
        }
      }
      else
      {
        v90 = 0;
        v91 = v6[13];
        if ( v91 )
          goto LABEL_163;
      }
      v150 = 0;
      if ( !v90 )
        goto LABEL_172;
      v10 = (*(_DWORD *)v90)-- == 1;
      if ( !v10 )
      {
LABEL_170:
        if ( !v91 )
          goto LABEL_172;
LABEL_171:
        v10 = (*(_DWORD *)v91)-- == 1;
        if ( !v10 )
          goto LABEL_172;
LABEL_219:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v91 + 8) + 48LL))(v91);
        goto LABEL_172;
      }
LABEL_165:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v90 + 8) + 48LL))(v90);
      if ( v91 )
        goto LABEL_171;
LABEL_172:
      v152 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
      v92 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *))(qword_1800DEEA0 + 88);
      v93 = (_DWORD *)v6[14];
      v151 = v92;
      if ( v93 )
      {
        ++*v93;
        v92 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *))(qword_1800DEEA0 + 88);
      }
      v94 = v149;
      if ( v149 )
        ++*v149;
      v95 = v6[15];
      v153 = v88;
      if ( v95 )
      {
        ++*(_DWORD *)v95;
        if ( !v94 )
        {
          v96 = 0;
          v10 = (*(_DWORD *)v95)-- == 1;
          if ( !v10 )
            goto LABEL_185;
          goto LABEL_221;
        }
        v96 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v94, v95);
        v10 = (*v94)-- == 1;
        if ( !v10 )
          goto LABEL_183;
      }
      else
      {
        v96 = 0;
        if ( !v94 )
          goto LABEL_185;
        v10 = (*v94)-- == 1;
        if ( !v10 )
        {
LABEL_183:
          if ( !v95 )
            goto LABEL_185;
LABEL_184:
          v10 = (*(_DWORD *)v95)-- == 1;
          if ( !v10 )
            goto LABEL_185;
LABEL_221:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v95 + 8) + 48LL))(v95);
          goto LABEL_185;
        }
      }
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v94 + 1) + 48LL))(v94);
      if ( v95 )
        goto LABEL_184;
LABEL_185:
      v97 = ((__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD))v92)(0, v96, 0xFFFFFFFFLL, 0);
      v98 = (_DWORD *)v6[16];
      if ( v98 )
        ++*v98;
      v99 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
      v100 = v149;
      if ( v149 )
        ++*v149;
      v101 = v6[17];
      if ( v101 )
      {
        ++*(_DWORD *)v101;
        if ( !v100 )
        {
          v102 = 0;
          v10 = (*(_DWORD *)v101)-- == 1;
          if ( !v10 )
            goto LABEL_198;
          goto LABEL_223;
        }
        v102 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v100, v101);
        v10 = (*v100)-- == 1;
        if ( !v10 )
          goto LABEL_196;
      }
      else
      {
        v102 = 0;
        if ( !v100 )
          goto LABEL_198;
        v10 = (*v100)-- == 1;
        if ( !v10 )
        {
LABEL_196:
          if ( !v101 )
            goto LABEL_198;
LABEL_197:
          v10 = (*(_DWORD *)v101)-- == 1;
          if ( !v10 )
            goto LABEL_198;
LABEL_223:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v101 + 8) + 48LL))(v101);
          goto LABEL_198;
        }
      }
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v100 + 1) + 48LL))(v100);
      if ( v101 )
        goto LABEL_197;
LABEL_198:
      v103 = v99(0, v102, 0xFFFFFFFFLL, 0);
      v104 = (_DWORD *)v6[18];
      if ( v104 )
        ++*v104;
      v105 = v151(5, v93, v97, v98, v103, v104);
      v17 = 1;
      v106 = v152(1, 1, v105);
      v107 = v153(0, v150, 1, 0, v106, 0);
      if ( !v107 )
        goto LABEL_247;
      v10 = (*(_DWORD *)v107)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v107 + 8) + 48LL))(v107);
    }
    else
    {
      v77 = v6[7];
      if ( v77 )
      {
        ++*(_DWORD *)v77;
        v78 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v77, 1);
        v10 = (*(_DWORD *)v77)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v77 + 8) + 48LL))(v77);
      }
      else
      {
        v78 = 0;
      }
      v108 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 40);
      v109 = v149;
      if ( v149 )
        ++*v149;
      v110 = v6[19];
      if ( v110 )
      {
        ++*(_DWORD *)v110;
        v111 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v143, v110, 1);
        v10 = (*(_DWORD *)v110)-- == 1;
        if ( v10 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v110 + 8) + 48LL))(v110);
      }
      else
      {
        v111 = 0;
      }
      v17 = 1;
      v112 = v108(1, 2, v109, v111);
      v113 = v73(0, v78, 1, 0, v112, 0);
      if ( !v113 )
        goto LABEL_247;
      v114 = v113;
      v115 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v113);
      v10 = (*(_DWORD *)v114)-- == 1;
      if ( v10 )
      {
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v114 + 8) + 48LL))(v114);
        if ( v115 )
        {
LABEL_225:
          if ( v115 == -1 )
            goto LABEL_247;
          v116 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
          v117 = v146;
          if ( v146 )
            ++*v146;
          v118 = v6[20];
          if ( v118 )
          {
            ++*(_DWORD *)v118;
            if ( v117 )
            {
              v119 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v117, v118);
              v10 = (*v117)-- == 1;
              if ( v10 )
                goto LABEL_231;
LABEL_304:
              if ( !v118 )
                goto LABEL_331;
            }
            else
            {
              v119 = 0;
            }
LABEL_329:
            v10 = (*(_DWORD *)v118)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v118 + 8) + 48LL))(v118);
            goto LABEL_331;
          }
          v119 = 0;
          if ( v117 )
          {
            v10 = (*v117)-- == 1;
            if ( !v10 )
              goto LABEL_304;
LABEL_231:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v117 + 1) + 48LL))(v117);
            if ( v118 )
              goto LABEL_329;
          }
LABEL_331:
          v139 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
          if ( v149 )
            ++*v149;
          v17 = 1;
          v140 = v139(1, 1);
          v142 = 0;
          v141 = v116(0, v119, 1, 0, v140, 0);
          if ( v141 )
          {
            v10 = (*(_DWORD *)v141)-- == 1;
            if ( v10 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v141 + 8) + 48LL))(v141);
            goto LABEL_336;
          }
          goto LABEL_247;
        }
      }
      else if ( v115 )
      {
        goto LABEL_225;
      }
    }
  }
  v120 = v146;
  if ( v146 )
    ++*v146;
  v121 = v6[1];
  if ( v121 )
  {
    ++*(_DWORD *)v121;
    if ( v120 )
    {
      v122 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v120, v121);
      v10 = (*v120)-- == 1;
      if ( v10 )
        goto LABEL_241;
LABEL_269:
      if ( !v121 )
        goto LABEL_274;
    }
    else
    {
      v122 = 0;
    }
LABEL_272:
    v10 = (*(_DWORD *)v121)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v121 + 8) + 48LL))(v121);
    goto LABEL_274;
  }
  v122 = 0;
  if ( v120 )
  {
    v10 = (*v120)-- == 1;
    if ( !v10 )
      goto LABEL_269;
LABEL_241:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v120 + 1) + 48LL))(v120);
    if ( v121 )
      goto LABEL_272;
  }
LABEL_274:
  v129 = v6[2];
  if ( v129 )
    ++*(_DWORD *)v129;
  v130 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
  v131 = v130;
  if ( v122 && v129 && v130 )
  {
    v132 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(v122, v129, v130);
    v10 = (*(_DWORD *)v122)-- == 1;
    if ( v10 )
      goto LABEL_283;
  }
  else
  {
    v132 = -1;
    if ( v122 )
    {
      v10 = (*(_DWORD *)v122)-- == 1;
      if ( v10 )
LABEL_283:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v122 + 8) + 48LL))(v122);
    }
  }
  if ( v129 )
  {
    v10 = (*(_DWORD *)v129)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v129 + 8) + 48LL))(v129);
  }
  if ( v131 )
  {
    v10 = (*(_DWORD *)v131)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v131 + 8) + 48LL))(v131);
  }
  if ( !v132 )
  {
    v133 = v146;
    if ( v146 )
      ++*v146;
    v134 = v6[1];
    if ( v134 )
    {
      ++*(_DWORD *)v134;
      if ( v133 )
      {
        v135 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v133, v134);
        v10 = (*v133)-- == 1;
        if ( v10 )
          goto LABEL_296;
LABEL_300:
        if ( !v134 )
          goto LABEL_309;
      }
      else
      {
        v135 = 0;
      }
LABEL_307:
      v10 = (*(_DWORD *)v134)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v134 + 8) + 48LL))(v134);
      goto LABEL_309;
    }
    v135 = 0;
    if ( v133 )
    {
      v10 = (*v133)-- == 1;
      if ( !v10 )
        goto LABEL_300;
LABEL_296:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v133 + 1) + 48LL))(v133);
      if ( v134 )
        goto LABEL_307;
    }
LABEL_309:
    v136 = v6[3];
    if ( v136 )
      ++*(_DWORD *)v136;
    v137 = v6[4];
    if ( v137 && (++*(_DWORD *)v137, v135) && v136 )
    {
      v138 = (*(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 416))(v135, v136, v137);
      v10 = (*(_DWORD *)v135)-- == 1;
      if ( v10 )
        goto LABEL_318;
    }
    else
    {
      v138 = -1;
      if ( v135 )
      {
        v10 = (*(_DWORD *)v135)-- == 1;
        if ( v10 )
LABEL_318:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v135 + 8) + 48LL))(v135);
      }
    }
    if ( v136 )
    {
      v10 = (*(_DWORD *)v136)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v136 + 8) + 48LL))(v136);
    }
    if ( v137 )
    {
      v10 = (*(_DWORD *)v137)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v137 + 8) + 48LL))(v137);
    }
    if ( !v138 )
    {
LABEL_336:
      v123 = (_DWORD *)v6[4];
      if ( v123 )
        goto LABEL_245;
      goto LABEL_246;
    }
  }
  v142 = 0;
  v124 = v146;
  if ( v146 )
    goto LABEL_248;
LABEL_250:
  v125 = v147;
  if ( v147 )
  {
    v10 = (*v147)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v125 + 1) + 48LL))();
  }
  v126 = v148;
  if ( v148 )
  {
    v10 = (*v148)-- == 1;
    if ( v10 )
    {
      (*(void (**)(void))(*((_QWORD *)v126 + 1) + 48LL))();
      v127 = v149;
      if ( !v149 )
        goto LABEL_257;
LABEL_256:
      v10 = (*v127)-- == 1;
      if ( !v10 )
        goto LABEL_257;
      (*(void (**)(void))(*((_QWORD *)v127 + 1) + 48LL))();
      if ( v17 != 1 )
        goto LABEL_264;
LABEL_258:
      (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
      return 0;
    }
  }
  v127 = v149;
  if ( v149 )
    goto LABEL_256;
LABEL_257:
  if ( v17 == 1 )
    goto LABEL_258;
LABEL_264:
  result = v142;
  if ( !v142 )
  {
    result = *(void **)(qword_1800DEEA0 + 224);
    if ( result )
    {
      ++*(_DWORD *)result;
      return result;
    }
    return 0;
  }
  return result;
}


// 0x18001a520 MergingLogic__queue_card_master_burn

void *__fastcall MergingLogic__queue_card_master_burn(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  void *result; // rax
  __int64 (__fastcall *v7)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbp
  __int64 v8; // rsi
  __int64 v9; // rbx
  bool v10; // zf
  __int64 v11; // rdi
  __int64 v12; // rsi
  __int64 v13; // rdi
  __int64 v14; // rbx
  int v15; // r14d
  __int64 v16; // rax
  _DWORD *v17; // rcx
  __int64 (__fastcall *v18)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rax
  _DWORD *v19; // rbx
  __int64 v20; // rdi
  __int64 v21; // rsi
  __int64 v22; // rbx
  __int64 v23; // rdi
  __int64 v24; // rsi
  _DWORD *v25; // rax
  _DWORD *v26; // rbx
  __int64 v27; // rsi
  _DWORD *v28; // rax
  _DWORD *v29; // rbx
  __int64 v30; // rsi
  _DWORD *v31; // r13
  _DWORD *v32; // rbx
  __int64 v33; // rsi
  _DWORD *v34; // rdi
  _DWORD *v35; // rbp
  __int64 v36; // rbx
  __int64 v37; // rsi
  _DWORD *v38; // r12
  _DWORD *v39; // r14
  __int64 v40; // rbp
  __int64 v41; // rbx
  _DWORD *v42; // rax
  _DWORD *v43; // rcx
  __int64 v44; // rax
  __int64 v45; // rax
  __int64 v46; // rax
  __int64 v47; // rsi
  __int64 v48; // rdi
  __int64 v49; // rsi
  __int64 (__fastcall *v50)(__int64, __int64, __int64); // rcx
  __int64 (__fastcall *v51)(_QWORD, __int64, __int64, _QWORD); // rdx
  _DWORD *v52; // rbx
  __int64 (__fastcall *v53)(_QWORD, __int64, __int64, _QWORD); // rbp
  _DWORD *v54; // rdi
  __int64 v55; // rsi
  __int64 v56; // rbx
  __int64 v57; // r14
  _DWORD *v58; // rcx
  __int64 (__fastcall *v59)(_QWORD, __int64, __int64, _QWORD); // rsi
  _DWORD *v60; // rdi
  __int64 v61; // rbx
  __int64 v62; // rbp
  __int64 v63; // rax
  _DWORD *v64; // r12
  __int64 (__fastcall *v65)(_QWORD, __int64, __int64, _QWORD); // rsi
  _DWORD *v66; // rbx
  __int64 v67; // rbp
  __int64 v68; // r13
  __int64 v69; // rdi
  __int64 v70; // r15
  __int64 v71; // rax
  __int64 v72; // rax
  __int64 v73; // rax
  __int64 v74; // rax
  _DWORD *v75; // rcx
  _DWORD *v76; // rcx
  _DWORD *v77; // rcx
  __int64 v78; // rax
  __int64 v79; // [rsp+70h] [rbp-B8h]
  __int64 v80; // [rsp+70h] [rbp-B8h]
  __int64 v81; // [rsp+78h] [rbp-B0h]
  _DWORD *v82; // [rsp+78h] [rbp-B0h]
  __int64 v83; // [rsp+80h] [rbp-A8h]
  __int64 v84; // [rsp+88h] [rbp-A0h]
  _DWORD *v85; // [rsp+90h] [rbp-98h]
  _DWORD *v86; // [rsp+90h] [rbp-98h]
  _DWORD *v87; // [rsp+98h] [rbp-90h]
  __int64 (__fastcall *v88)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64); // [rsp+98h] [rbp-90h]
  __int64 (__fastcall *v89)(_QWORD, _QWORD, _QWORD); // [rsp+A0h] [rbp-88h]
  __int64 (__fastcall *v90)(__int64, __int64, __int64); // [rsp+A0h] [rbp-88h]
  __int64 (__fastcall *v91)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+A8h] [rbp-80h]
  __int64 (__fastcall *v92)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+A8h] [rbp-80h]
  _BYTE v93[8]; // [rsp+B0h] [rbp-78h] BYREF
  __int64 v94; // [rsp+B8h] [rbp-70h]
  _QWORD *v95; // [rsp+C8h] [rbp-60h]
  _DWORD *v96; // [rsp+D0h] [rbp-58h] BYREF
  _DWORD *v97; // [rsp+D8h] [rbp-50h]
  _DWORD *v98; // [rsp+E0h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v93, 0, 56);
  v94 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v95 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v93, args, 2, &v96) )
    return 0;
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 48);
  v8 = v4[3];
  if ( v8 )
  {
    ++*(_DWORD *)v8;
    v9 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v93, v8, 1);
    v10 = (*(_DWORD *)v8)-- == 1;
    if ( !v10 )
    {
      v11 = v4[4];
      if ( v11 )
        goto LABEL_8;
LABEL_13:
      v12 = 0;
      if ( !v9 )
        goto LABEL_17;
      v10 = (*(_DWORD *)v9)-- == 1;
      if ( v10 )
      {
LABEL_10:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
        if ( !v11 )
        {
LABEL_17:
          v13 = v4[5];
          if ( v13 )
            goto LABEL_18;
LABEL_26:
          v14 = 0;
          if ( !v12 )
            goto LABEL_31;
          v10 = (*(_DWORD *)v12)-- == 1;
          if ( v10 )
            goto LABEL_20;
LABEL_28:
          if ( !v13 )
            goto LABEL_31;
LABEL_29:
          v10 = (*(_DWORD *)v13)-- == 1;
          if ( !v10 )
            goto LABEL_31;
          goto LABEL_30;
        }
        goto LABEL_16;
      }
LABEL_15:
      if ( !v11 )
        goto LABEL_17;
LABEL_16:
      v10 = (*(_DWORD *)v11)-- == 1;
      if ( !v10 )
        goto LABEL_17;
      goto LABEL_25;
    }
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    v11 = v4[4];
    if ( !v11 )
      goto LABEL_13;
  }
  else
  {
    v9 = 0;
    v11 = v4[4];
    if ( !v11 )
      goto LABEL_13;
  }
LABEL_8:
  ++*(_DWORD *)v11;
  if ( v9 )
  {
    v12 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v9, v11);
    v10 = (*(_DWORD *)v9)-- == 1;
    if ( v10 )
      goto LABEL_10;
    goto LABEL_15;
  }
  v12 = 0;
  v10 = (*(_DWORD *)v11)-- == 1;
  if ( !v10 )
    goto LABEL_17;
LABEL_25:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
  v13 = v4[5];
  if ( !v13 )
    goto LABEL_26;
LABEL_18:
  ++*(_DWORD *)v13;
  if ( !v12 )
  {
    v14 = 0;
    v10 = (*(_DWORD *)v13)-- == 1;
    if ( !v10 )
      goto LABEL_31;
LABEL_30:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
    goto LABEL_31;
  }
  v14 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v12, v13);
  v10 = (*(_DWORD *)v12)-- == 1;
  if ( !v10 )
    goto LABEL_28;
LABEL_20:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  if ( v13 )
    goto LABEL_29;
LABEL_31:
  v15 = 0;
  v16 = v7(0, v14, 0, 0, 0, 0);
  if ( !v16 )
    goto LABEL_216;
  v17 = v98;
  v98 = (_DWORD *)v16;
  if ( v17 )
  {
    v10 = (*v17)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v17 + 1) + 48LL))();
  }
  v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v19 = v96;
  if ( v96 )
    ++*v96;
  v20 = v4[6];
  v91 = v18;
  if ( !v20 )
  {
    v21 = 0;
    if ( !v19 )
      goto LABEL_48;
    v10 = (*v19)-- == 1;
    if ( v10 )
    {
LABEL_40:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v19 + 1) + 48LL))(v19);
      if ( !v20 )
      {
LABEL_48:
        v22 = v4[7];
        if ( v22 )
          goto LABEL_49;
LABEL_55:
        v23 = 0;
        if ( !v21 )
          goto LABEL_59;
        v10 = (*(_DWORD *)v21)-- == 1;
        if ( v10 )
        {
LABEL_51:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
          if ( !v22 )
          {
LABEL_59:
            v24 = v4[8];
            if ( v24 )
              goto LABEL_60;
LABEL_66:
            v81 = 0;
            if ( !v23 )
              goto LABEL_70;
            v10 = (*(_DWORD *)v23)-- == 1;
            if ( v10 )
              goto LABEL_62;
LABEL_68:
            if ( !v24 )
              goto LABEL_70;
LABEL_69:
            v10 = (*(_DWORD *)v24)-- == 1;
            if ( !v10 )
              goto LABEL_70;
LABEL_151:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v24 + 8) + 48LL))(v24);
            goto LABEL_70;
          }
          goto LABEL_58;
        }
LABEL_57:
        if ( !v22 )
          goto LABEL_59;
LABEL_58:
        v10 = (*(_DWORD *)v22)-- == 1;
        if ( !v10 )
          goto LABEL_59;
        goto LABEL_65;
      }
      goto LABEL_47;
    }
LABEL_46:
    if ( !v20 )
      goto LABEL_48;
LABEL_47:
    v10 = (*(_DWORD *)v20)-- == 1;
    if ( !v10 )
      goto LABEL_48;
    goto LABEL_54;
  }
  ++*(_DWORD *)v20;
  if ( v19 )
  {
    v21 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v19, v20);
    v10 = (*v19)-- == 1;
    if ( v10 )
      goto LABEL_40;
    goto LABEL_46;
  }
  v21 = 0;
  v10 = (*(_DWORD *)v20)-- == 1;
  if ( !v10 )
    goto LABEL_48;
LABEL_54:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
  v22 = v4[7];
  if ( !v22 )
    goto LABEL_55;
LABEL_49:
  ++*(_DWORD *)v22;
  if ( v21 )
  {
    v23 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v21, v22);
    v10 = (*(_DWORD *)v21)-- == 1;
    if ( v10 )
      goto LABEL_51;
    goto LABEL_57;
  }
  v23 = 0;
  v10 = (*(_DWORD *)v22)-- == 1;
  if ( !v10 )
    goto LABEL_59;
LABEL_65:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
  v24 = v4[8];
  if ( !v24 )
    goto LABEL_66;
LABEL_60:
  ++*(_DWORD *)v24;
  if ( !v23 )
  {
    v81 = 0;
    v10 = (*(_DWORD *)v24)-- == 1;
    if ( !v10 )
      goto LABEL_70;
    goto LABEL_151;
  }
  v81 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v23, v24);
  v10 = (*(_DWORD *)v23)-- == 1;
  if ( !v10 )
    goto LABEL_68;
LABEL_62:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v23 + 8) + 48LL))(v23);
  if ( v24 )
    goto LABEL_69;
LABEL_70:
  v89 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 40);
  v25 = (_DWORD *)v4[9];
  if ( v25 )
    ++*v25;
  v87 = v25;
  v26 = v97;
  if ( v97 )
    ++*v97;
  v27 = v4[9];
  if ( !v27 )
  {
    v79 = 0;
    if ( !v26 )
      goto LABEL_83;
    v10 = (*v26)-- == 1;
    if ( v10 )
    {
LABEL_77:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v26 + 1) + 48LL))(v26);
      if ( !v27 )
      {
LABEL_83:
        v28 = (_DWORD *)v4[10];
        if ( !v28 )
          goto LABEL_85;
        goto LABEL_84;
      }
      goto LABEL_82;
    }
LABEL_81:
    if ( !v27 )
      goto LABEL_83;
LABEL_82:
    v10 = (*(_DWORD *)v27)-- == 1;
    if ( !v10 )
      goto LABEL_83;
    goto LABEL_153;
  }
  ++*(_DWORD *)v27;
  if ( v26 )
  {
    v79 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v26, v27);
    v10 = (*v26)-- == 1;
    if ( v10 )
      goto LABEL_77;
    goto LABEL_81;
  }
  v79 = 0;
  v10 = (*(_DWORD *)v27)-- == 1;
  if ( !v10 )
    goto LABEL_83;
LABEL_153:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  v28 = (_DWORD *)v4[10];
  if ( v28 )
LABEL_84:
    ++*v28;
LABEL_85:
  v85 = v28;
  v29 = v97;
  if ( v97 )
    ++*v97;
  v30 = v4[10];
  if ( !v30 )
  {
    v84 = 0;
    if ( !v29 )
      goto LABEL_96;
    v10 = (*v29)-- == 1;
    if ( v10 )
    {
LABEL_90:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v29 + 1) + 48LL))(v29);
      if ( !v30 )
      {
LABEL_96:
        v31 = (_DWORD *)v4[11];
        if ( !v31 )
          goto LABEL_98;
        goto LABEL_97;
      }
      goto LABEL_95;
    }
LABEL_94:
    if ( !v30 )
      goto LABEL_96;
LABEL_95:
    v10 = (*(_DWORD *)v30)-- == 1;
    if ( !v10 )
      goto LABEL_96;
    goto LABEL_156;
  }
  ++*(_DWORD *)v30;
  if ( v29 )
  {
    v84 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v29, v30);
    v10 = (*v29)-- == 1;
    if ( v10 )
      goto LABEL_90;
    goto LABEL_94;
  }
  v84 = 0;
  v10 = (*(_DWORD *)v30)-- == 1;
  if ( !v10 )
    goto LABEL_96;
LABEL_156:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
  v31 = (_DWORD *)v4[11];
  if ( v31 )
LABEL_97:
    ++*v31;
LABEL_98:
  v32 = v97;
  if ( v97 )
    ++*v97;
  v33 = v4[12];
  if ( !v33 )
  {
    v83 = 0;
    v34 = 0;
    if ( !v32 )
      goto LABEL_111;
    v10 = (*v32)-- == 1;
    if ( v10 )
      goto LABEL_103;
LABEL_107:
    if ( !v33 )
      goto LABEL_109;
LABEL_108:
    v10 = (*(_DWORD *)v33)-- == 1;
    if ( !v10 )
      goto LABEL_109;
    goto LABEL_159;
  }
  ++*(_DWORD *)v33;
  if ( !v32 )
  {
    v83 = 0;
    v10 = (*(_DWORD *)v33)-- == 1;
    if ( !v10 )
      goto LABEL_109;
LABEL_159:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v33 + 8) + 48LL))(v33);
    v34 = (_DWORD *)v4[12];
    if ( v34 )
      goto LABEL_110;
    goto LABEL_160;
  }
  v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v32, v33);
  v10 = (*v32)-- == 1;
  if ( !v10 )
    goto LABEL_107;
LABEL_103:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v32 + 1) + 48LL))(v32);
  if ( v33 )
    goto LABEL_108;
LABEL_109:
  v34 = (_DWORD *)v4[12];
  if ( v34 )
  {
LABEL_110:
    ++*v34;
LABEL_111:
    v35 = v97;
    if ( !v97 )
      goto LABEL_113;
    goto LABEL_112;
  }
LABEL_160:
  v34 = 0;
  v35 = v97;
  if ( v97 )
LABEL_112:
    ++*v35;
LABEL_113:
  v36 = v4[12];
  if ( !v36 )
  {
    v37 = 0;
    if ( !v35 )
      goto LABEL_122;
    v10 = (*v35)-- == 1;
    if ( v10 )
    {
LABEL_116:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v35 + 1) + 48LL))(v35);
      if ( !v36 )
      {
LABEL_122:
        v38 = (_DWORD *)v4[13];
        if ( !v38 )
          goto LABEL_124;
        goto LABEL_123;
      }
      goto LABEL_121;
    }
LABEL_120:
    if ( !v36 )
      goto LABEL_122;
LABEL_121:
    v10 = (*(_DWORD *)v36)-- == 1;
    if ( !v10 )
      goto LABEL_122;
    goto LABEL_163;
  }
  ++*(_DWORD *)v36;
  if ( v35 )
  {
    v37 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v35, v36);
    v10 = (*v35)-- == 1;
    if ( v10 )
      goto LABEL_116;
    goto LABEL_120;
  }
  v37 = 0;
  v10 = (*(_DWORD *)v36)-- == 1;
  if ( !v10 )
    goto LABEL_122;
LABEL_163:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  v38 = (_DWORD *)v4[13];
  if ( v38 )
LABEL_123:
    ++*v38;
LABEL_124:
  v39 = v97;
  if ( v97 )
    ++*v97;
  v40 = v4[13];
  if ( !v40 )
  {
    v41 = 0;
    if ( !v39 )
      goto LABEL_135;
    v10 = (*v39)-- == 1;
    if ( v10 )
    {
LABEL_129:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v39 + 1) + 48LL))(v39);
      if ( !v40 )
      {
LABEL_135:
        v42 = (_DWORD *)v4[14];
        if ( !v42 )
          goto LABEL_137;
        goto LABEL_136;
      }
      goto LABEL_134;
    }
LABEL_133:
    if ( !v40 )
      goto LABEL_135;
LABEL_134:
    v10 = (*(_DWORD *)v40)-- == 1;
    if ( !v10 )
      goto LABEL_135;
    goto LABEL_166;
  }
  ++*(_DWORD *)v40;
  if ( v39 )
  {
    v41 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v39, v40);
    v10 = (*v39)-- == 1;
    if ( v10 )
      goto LABEL_129;
    goto LABEL_133;
  }
  v41 = 0;
  v10 = (*(_DWORD *)v40)-- == 1;
  if ( !v10 )
    goto LABEL_135;
LABEL_166:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
  v42 = (_DWORD *)v4[14];
  if ( v42 )
LABEL_136:
    ++*v42;
LABEL_137:
  v43 = v98;
  if ( v98 )
    ++*v98;
  v44 = ((__int64 (__fastcall *)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *))v89)(
          3,
          6,
          v87,
          v79,
          v85,
          v84,
          v31,
          v83,
          v34,
          v37,
          v38,
          v41,
          v42,
          v43);
  v45 = v89(1, 1, v44);
  v15 = 0;
  v46 = v91(0, v81, 1, 0, v45, 0);
  if ( v46 )
  {
    v10 = (*(_DWORD *)v46)-- == 1;
    if ( v10 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
    v47 = v4[15];
    v92 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    if ( v47 )
    {
      ++*(_DWORD *)v47;
      v48 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v93, v47, 1);
      v10 = (*(_DWORD *)v47)-- == 1;
      if ( v10 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
      v49 = v4[16];
      if ( v49 )
      {
LABEL_146:
        ++*(_DWORD *)v49;
        if ( !v48 )
        {
          v80 = 0;
          v10 = (*(_DWORD *)v49)-- == 1;
          if ( !v10 )
            goto LABEL_173;
          goto LABEL_233;
        }
        v80 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v48, v49);
        v10 = (*(_DWORD *)v48)-- == 1;
        if ( v10 )
          goto LABEL_148;
        goto LABEL_171;
      }
    }
    else
    {
      v48 = 0;
      v49 = v4[16];
      if ( v49 )
        goto LABEL_146;
    }
    v80 = 0;
    if ( !v48 )
      goto LABEL_173;
    v10 = (*(_DWORD *)v48)-- == 1;
    if ( v10 )
    {
LABEL_148:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v48 + 8) + 48LL))(v48);
      if ( !v49 )
      {
LABEL_173:
        v50 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
        v51 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
        v52 = (_DWORD *)v4[17];
        v53 = v51;
        if ( v52 )
        {
          ++*v52;
          v53 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
        }
        v54 = v97;
        if ( v97 )
          ++*v97;
        v55 = v4[9];
        v90 = v50;
        v88 = (__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64))v51;
        v86 = v52;
        if ( v55 )
        {
          ++*(_DWORD *)v55;
          if ( !v54 )
          {
            v56 = 0;
            v10 = (*(_DWORD *)v55)-- == 1;
            if ( !v10 )
              goto LABEL_186;
            goto LABEL_235;
          }
          v56 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v54, v55);
          v10 = (*v54)-- == 1;
          if ( v10 )
            goto LABEL_180;
        }
        else
        {
          v56 = 0;
          if ( !v54 )
            goto LABEL_186;
          v10 = (*v54)-- == 1;
          if ( v10 )
          {
LABEL_180:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v54 + 1) + 48LL))(v54);
            if ( !v55 )
            {
LABEL_186:
              v57 = v53(0, v56, 0xFFFFFFFFLL, 0);
              v58 = (_DWORD *)v4[18];
              if ( v58 )
                ++*v58;
              v59 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
              v60 = v97;
              if ( v97 )
                ++*v97;
              v61 = v4[10];
              v82 = v58;
              if ( v61 )
              {
                ++*(_DWORD *)v61;
                if ( !v60 )
                {
                  v62 = 0;
                  v10 = (*(_DWORD *)v61)-- == 1;
                  if ( !v10 )
                    goto LABEL_199;
                  goto LABEL_237;
                }
                v62 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v60, v61);
                v10 = (*v60)-- == 1;
                if ( v10 )
                  goto LABEL_193;
              }
              else
              {
                v62 = 0;
                if ( !v60 )
                  goto LABEL_199;
                v10 = (*v60)-- == 1;
                if ( v10 )
                {
LABEL_193:
                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v60 + 1) + 48LL))(v60);
                  if ( !v61 )
                  {
LABEL_199:
                    v63 = v59(0, v62, 0xFFFFFFFFLL, 0);
                    v64 = (_DWORD *)v4[19];
                    if ( v64 )
                      ++*v64;
                    v65 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
                    v66 = v97;
                    if ( v97 )
                      ++*v97;
                    v67 = v4[12];
                    v68 = v63;
                    if ( v67 )
                    {
                      ++*(_DWORD *)v67;
                      if ( !v66 )
                      {
                        v69 = 0;
                        v70 = v57;
                        v10 = (*(_DWORD *)v67)-- == 1;
                        if ( !v10 )
                          goto LABEL_212;
                        goto LABEL_239;
                      }
                      v69 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v66, v67);
                      v70 = v57;
                      v10 = (*v66)-- == 1;
                      if ( v10 )
                        goto LABEL_206;
                    }
                    else
                    {
                      v69 = 0;
                      v70 = v57;
                      if ( !v66 )
                        goto LABEL_212;
                      v10 = (*v66)-- == 1;
                      if ( v10 )
                      {
LABEL_206:
                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v66 + 1) + 48LL))(v66);
                        if ( !v67 )
                        {
LABEL_212:
                          v15 = 0;
                          v71 = v65(0, v69, 0xFFFFFFFFLL, 0);
                          v72 = v88(6, v86, v70, v82, v68, v64, v71);
                          v73 = v90(1, 1, v72);
                          v74 = v92(0, v80, 1, 0, v73, 0);
                          if ( v74 )
                          {
                            v10 = (*(_DWORD *)v74)-- == 1;
                            if ( v10 )
                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v74 + 8) + 48LL))(v74);
                            v15 = -1;
                          }
                          goto LABEL_216;
                        }
                        goto LABEL_211;
                      }
                    }
                    if ( !v67 )
                      goto LABEL_212;
LABEL_211:
                    v10 = (*(_DWORD *)v67)-- == 1;
                    if ( !v10 )
                      goto LABEL_212;
LABEL_239:
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
                    goto LABEL_212;
                  }
                  goto LABEL_198;
                }
              }
              if ( !v61 )
                goto LABEL_199;
LABEL_198:
              v10 = (*(_DWORD *)v61)-- == 1;
              if ( !v10 )
                goto LABEL_199;
LABEL_237:
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
              goto LABEL_199;
            }
            goto LABEL_185;
          }
        }
        if ( !v55 )
          goto LABEL_186;
LABEL_185:
        v10 = (*(_DWORD *)v55)-- == 1;
        if ( !v10 )
          goto LABEL_186;
LABEL_235:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
        goto LABEL_186;
      }
      goto LABEL_172;
    }
LABEL_171:
    if ( !v49 )
      goto LABEL_173;
LABEL_172:
    v10 = (*(_DWORD *)v49)-- == 1;
    if ( !v10 )
      goto LABEL_173;
LABEL_233:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
    goto LABEL_173;
  }
LABEL_216:
  v75 = v96;
  if ( v96 )
  {
    v10 = (*v96)-- == 1;
    if ( v10 )
      (*(void (**)(void))(*((_QWORD *)v75 + 1) + 48LL))();
  }
  v76 = v97;
  if ( v97 && (v10 = *v97 == 1, --*v97, v10) )
  {
    (*(void (**)(void))(*((_QWORD *)v76 + 1) + 48LL))();
    v77 = v98;
    if ( !v98 )
    {
LABEL_223:
      v78 = qword_1800DEEA0;
      if ( v15 )
        goto LABEL_224;
LABEL_231:
      (*(void (__fastcall **)(__int64))(v78 + 56))(1);
      return 0;
    }
  }
  else
  {
    v77 = v98;
    if ( !v98 )
      goto LABEL_223;
  }
  v10 = (*v77)-- == 1;
  if ( !v10 )
    goto LABEL_223;
  (*(void (**)(void))(*((_QWORD *)v77 + 1) + 48LL))();
  v78 = qword_1800DEEA0;
  if ( !v15 )
    goto LABEL_231;
LABEL_224:
  if ( (*(__int64 (**)(void))(v78 + 296))() )
    (*(void (**)(void))(qword_1800DEEA0 + 288))();
  result = *(void **)(qword_1800DEEA0 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}
