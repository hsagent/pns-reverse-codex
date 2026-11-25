// 0x18001b1c0 MergingLogic__queue_card_master_merge

void *__fastcall MergingLogic__queue_card_master_merge(void *frame, void *args)
{
  __int64 v4; // r13
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  __int64 *v6; // r13
  __int64 (__fastcall *v7)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v8; // rbx
  __int64 v9; // rdi
  __int64 v10; // rsi
  bool v11; // zf
  __int64 v12; // rdi
  __int64 v13; // rbx
  __int64 v14; // rsi
  __int64 v15; // r14
  __int64 (__fastcall *v16)(__int64, __int64, __int64); // rbp
  _DWORD *v17; // rdi
  __int64 v18; // rsi
  __int64 v19; // rbx
  int v20; // r15d
  __int64 v21; // rax
  _DWORD *v22; // rsi
  __int64 v23; // rax
  _DWORD *v24; // rcx
  __int64 (__fastcall *v25)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v26; // rbx
  __int64 v27; // rdi
  __int64 v28; // rsi
  __int64 v29; // rdi
  __int64 v30; // rbx
  __int64 v31; // rsi
  __int64 v32; // r14
  __int64 (__fastcall *v33)(__int64, __int64, __int64); // rbp
  _DWORD *v34; // rdi
  __int64 v35; // rsi
  __int64 v36; // rbx
  __int64 v37; // rax
  __int64 v38; // rax
  _DWORD *v39; // rcx
  _DWORD *v40; // rsi
  int v41; // edi
  __int64 v42; // rsi
  int v43; // eax
  int v44; // edi
  _DWORD *v45; // rbx
  __int64 v46; // rdi
  __int64 v47; // rsi
  _DWORD *v48; // rsi
  int v49; // edi
  int v50; // eax
  __int64 (__fastcall *v51)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v52; // rbx
  __int64 v53; // rsi
  __int64 v54; // rdi
  __int64 (__fastcall *v55)(_DWORD *, __int64); // rax
  _DWORD *v56; // rcx
  __int64 v57; // rax
  __int64 v58; // rdi
  __int64 v59; // rbx
  _DWORD *v60; // rcx
  _DWORD *v61; // rbx
  __int64 v62; // rdi
  __int64 v63; // rsi
  __int64 (__fastcall *v64)(_DWORD *, __int64); // rax
  _DWORD *v65; // rcx
  __int64 v66; // rax
  __int64 v67; // rdi
  __int64 v68; // rbx
  _DWORD *v69; // rcx
  _DWORD *v70; // rsi
  int v71; // edi
  __int64 v72; // rsi
  int v73; // eax
  __int64 (__fastcall *v74)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v75)(char *, __int64, __int64, __int64); // r12
  _DWORD *v76; // rbx
  __int64 v77; // rdi
  __int64 v78; // rsi
  __int64 (__fastcall *v79)(__int64, __int64); // rax
  _DWORD *v80; // r8
  __int64 v81; // rax
  __int64 v82; // rax
  __int64 v83; // rdi
  int v84; // esi
  int v85; // eax
  __int64 (__fastcall *v86)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v87; // rbx
  __int64 v88; // rsi
  __int64 v89; // rdi
  __int64 (__fastcall *v90)(__int64, __int64); // rax
  _DWORD *v91; // r8
  __int64 v92; // rax
  __int64 v93; // r14
  _DWORD *v94; // rsi
  __int64 v95; // rdi
  __int64 v96; // rbx
  __int64 v97; // rax
  int v98; // eax
  int v99; // edi
  __int64 (__fastcall *v100)(char *, __int64, __int64, __int64); // rbp
  _DWORD *v101; // rsi
  __int64 v102; // rdi
  __int64 v103; // r14
  __int64 (__fastcall *v104)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 (__fastcall *v105)(char *, __int64, __int64, __int64); // r12
  _DWORD *v106; // rbx
  __int64 v107; // rdi
  __int64 v108; // rsi
  _DWORD *v109; // rsi
  __int64 v110; // rbx
  __int64 v111; // rdi
  __int64 v112; // rbx
  __int64 v113; // rsi
  __int64 v114; // rax
  __int64 v115; // rsi
  int v116; // eax
  int v117; // edi
  __int64 (__fastcall *v118)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v119; // rsi
  __int64 v120; // r14
  __int64 (__fastcall *v121)(char *, __int64, __int64, __int64); // rbp
  _DWORD *v122; // rsi
  __int64 v123; // rdi
  __int64 v124; // r14
  __int64 (__fastcall *v125)(__int64, __int64); // rax
  _DWORD *v126; // r8
  __int64 v127; // rax
  __int64 v128; // rax
  __int64 v129; // rdi
  int v130; // esi
  _DWORD *v131; // rcx
  __int64 (__fastcall *v132)(__int64, __int64); // rax
  _DWORD *v133; // r8
  __int64 v134; // rax
  __int64 v135; // r14
  _DWORD *v136; // rsi
  __int64 v137; // rdi
  __int64 v138; // rbx
  __int64 v139; // rax
  __int64 (__fastcall *v140)(__int64, __int64, __int64); // rbp
  _DWORD *v141; // rsi
  int v142; // edi
  __int64 (__fastcall *v143)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  _DWORD *v144; // rdi
  __int64 v145; // rbx
  __int64 v146; // rsi
  __int64 v147; // rsi
  _DWORD *v148; // rsi
  __int64 v149; // rbx
  __int64 v150; // rdi
  __int64 v151; // rbx
  __int64 v152; // rsi
  __int64 v153; // rax
  _DWORD *v154; // rdi
  __int64 v155; // rbx
  __int64 (__fastcall *v156)(__int64, __int64); // rax
  _DWORD *v157; // r8
  _DWORD *v158; // r9
  __int64 v159; // rax
  __int64 v160; // rax
  _DWORD *v161; // rax
  _DWORD *v162; // rcx
  __int64 (__fastcall *v163)(char *, __int64, _DWORD *); // rbp
  _DWORD *v164; // r9
  __int64 v165; // rax
  __int64 v166; // rsi
  int v167; // edi
  _DWORD *v168; // rbx
  __int64 v169; // rdi
  __int64 v170; // rsi
  __int64 v171; // rdi
  __int64 (__fastcall *v172)(__int64, __int64, __int64, __int64, __int64, _DWORD *); // r14
  _DWORD *v173; // rsi
  __int64 v174; // rdi
  __int64 v175; // rbp
  _DWORD *v176; // rsi
  __int64 v177; // rdi
  __int64 v178; // r12
  _DWORD *v179; // rbx
  __int64 v180; // rsi
  __int64 v181; // rdi
  _DWORD *v182; // rax
  __int64 v183; // rax
  __int64 v184; // rax
  __int64 v185; // rdi
  __int64 v186; // rcx
  int v187; // esi
  __int64 v188; // rsi
  int v189; // edi
  __int64 v190; // rsi
  __int64 v191; // rdi
  __int64 v192; // rsi
  _DWORD *v193; // rbx
  __int64 v194; // rdi
  __int64 v195; // rsi
  __int64 (__fastcall *v196)(_QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v197; // rbx
  __int64 v198; // rdi
  __int64 v199; // rsi
  _DWORD *v200; // r14
  __int64 (__fastcall *v201)(_QWORD, __int64, __int64, _QWORD); // rbp
  _DWORD *v202; // rdi
  __int64 v203; // rbx
  __int64 v204; // rsi
  __int64 v205; // rbp
  _DWORD *v206; // r15
  __int64 (__fastcall *v207)(_QWORD, __int64, __int64, _QWORD); // r12
  _DWORD *v208; // rdi
  __int64 v209; // rsi
  __int64 v210; // rbx
  __int64 v211; // rax
  _DWORD *v212; // rcx
  __int64 v213; // rax
  __int64 v214; // rax
  __int64 v215; // rax
  _DWORD *v216; // rcx
  __int64 v217; // rbx
  __int64 v218; // rdi
  __int64 v219; // rsi
  _DWORD *v220; // rsi
  _DWORD *v221; // rbx
  __int64 v222; // rdi
  _DWORD *v223; // r15
  _DWORD *v224; // rdi
  __int64 v225; // rbx
  __int64 v226; // r12
  _DWORD *v227; // r14
  _DWORD *v228; // rbp
  __int64 v229; // rdi
  __int64 v230; // rbx
  _DWORD *v231; // rax
  _DWORD *v232; // rcx
  __int64 v233; // rax
  __int64 v234; // rax
  __int64 v235; // rax
  __int64 (__fastcall *v236)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v237; // rsi
  __int64 v238; // r12
  __int64 (__fastcall *v239)(__int64, __int64, __int64); // rdi
  _DWORD *v240; // rbp
  __int64 v241; // rbx
  __int64 v242; // rsi
  _DWORD *v243; // r9
  __int64 v244; // rax
  __int64 v245; // rax
  __int64 v246; // rdi
  int v247; // esi
  _DWORD *v248; // rbx
  __int64 v249; // rdi
  __int64 v250; // rsi
  _DWORD *v251; // rcx
  _DWORD *v252; // rcx
  _DWORD *v253; // rcx
  _DWORD *v254; // rcx
  _DWORD *v255; // rcx
  _DWORD *v256; // rcx
  __int64 v257; // rcx
  __int64 v259; // rdi
  __int64 (__fastcall *v260)(__int64, __int64, __int64, __int64, __int64, _DWORD *); // r14
  _DWORD *v261; // rsi
  __int64 v262; // rdi
  __int64 v263; // r12
  _DWORD *v264; // rsi
  __int64 v265; // rdi
  __int64 v266; // rbx
  _DWORD *v267; // rbp
  __int64 v268; // rsi
  __int64 v269; // rdi
  _DWORD *v270; // rax
  __int64 v271; // rax
  __int64 v272; // rax
  __int64 v273; // rsi
  __int64 v274; // rdi
  __int64 v275; // rsi
  __int64 (__fastcall *v276)(_QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v277; // rbx
  __int64 v278; // rsi
  __int64 v279; // rdi
  _DWORD *v280; // r12
  __int64 (__fastcall *v281)(_QWORD, __int64, __int64, _QWORD); // rdi
  _DWORD *v282; // rbp
  __int64 v283; // rsi
  __int64 v284; // rbx
  __int64 v285; // r14
  _DWORD *v286; // r15
  __int64 (__fastcall *v287)(_QWORD, __int64, __int64, _QWORD); // rdi
  _DWORD *v288; // rbp
  __int64 v289; // rsi
  __int64 v290; // rbx
  __int64 v291; // rbx
  _DWORD *v292; // rdi
  __int64 (__fastcall *v293)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v294; // rdx
  __int64 v295; // rax
  __int64 v296; // rax
  __int64 v297; // rax
  __int64 v298; // rax
  __int64 v299; // [rsp+58h] [rbp-E0h]
  _DWORD *v300; // [rsp+58h] [rbp-E0h]
  __int64 (__fastcall *v301)(_QWORD, _QWORD, _QWORD); // [rsp+58h] [rbp-E0h]
  __int64 v302; // [rsp+58h] [rbp-E0h]
  __int64 (__fastcall *v303)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+58h] [rbp-E0h]
  __int64 (__fastcall *v304)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+60h] [rbp-D8h]
  __int64 (__fastcall *v305)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+60h] [rbp-D8h]
  __int64 (__fastcall *v306)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+60h] [rbp-D8h]
  _DWORD *v307; // [rsp+60h] [rbp-D8h]
  __int64 v308; // [rsp+68h] [rbp-D0h]
  __int64 v309; // [rsp+68h] [rbp-D0h]
  __int64 (__fastcall *v310)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *); // [rsp+70h] [rbp-C8h]
  __int64 v311; // [rsp+70h] [rbp-C8h]
  __int64 (__fastcall *v312)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64); // [rsp+70h] [rbp-C8h]
  __int64 (__fastcall *v313)(__int64, __int64, __int64); // [rsp+78h] [rbp-C0h]
  __int64 v314; // [rsp+78h] [rbp-C0h]
  __int64 (__fastcall *v315)(__int64, __int64, __int64); // [rsp+78h] [rbp-C0h]
  char v316[8]; // [rsp+80h] [rbp-B8h] BYREF
  __int64 v317; // [rsp+88h] [rbp-B0h]
  __int64 v318; // [rsp+98h] [rbp-A0h]
  _DWORD *v319; // [rsp+A0h] [rbp-98h] BYREF
  _DWORD *v320; // [rsp+A8h] [rbp-90h]
  _DWORD *v321; // [rsp+B0h] [rbp-88h]
  _DWORD *v322; // [rsp+B8h] [rbp-80h]
  _DWORD *v323; // [rsp+C0h] [rbp-78h]
  _DWORD *v324; // [rsp+C8h] [rbp-70h]
  _DWORD *v325; // [rsp+D0h] [rbp-68h]
  _DWORD *v326; // [rsp+D8h] [rbp-60h]
  __int64 v327; // [rsp+E0h] [rbp-58h]
  __int64 v328; // [rsp+F0h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v316, 0, 104);
  v317 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v318 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v316, args, 3, &v319) )
    return 0;
  v6 = (__int64 *)(v4 + 24);
  v7 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v8 = v319;
  if ( v319 )
    ++*v319;
  v9 = *v6;
  if ( !*v6 )
  {
    v10 = 0;
    if ( !v8 )
      goto LABEL_15;
    v11 = (*v8)-- == 1;
    if ( v11 )
    {
LABEL_9:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v8 + 1) + 48LL))(v8);
      if ( !v9 )
      {
LABEL_15:
        v12 = v6[1];
        if ( v12 )
          goto LABEL_16;
LABEL_22:
        v13 = 0;
        if ( !v10 )
          goto LABEL_26;
        v11 = (*(_DWORD *)v10)-- == 1;
        if ( v11 )
        {
LABEL_18:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
          if ( !v12 )
          {
LABEL_26:
            v14 = v6[2];
            if ( v14 )
              goto LABEL_27;
LABEL_33:
            v15 = 0;
            if ( !v13 )
              goto LABEL_37;
            v11 = (*(_DWORD *)v13)-- == 1;
            if ( v11 )
              goto LABEL_29;
LABEL_35:
            if ( !v14 )
              goto LABEL_37;
LABEL_36:
            v11 = (*(_DWORD *)v14)-- == 1;
            if ( !v11 )
              goto LABEL_37;
LABEL_60:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
            goto LABEL_37;
          }
          goto LABEL_25;
        }
LABEL_24:
        if ( !v12 )
          goto LABEL_26;
LABEL_25:
        v11 = (*(_DWORD *)v12)-- == 1;
        if ( !v11 )
          goto LABEL_26;
        goto LABEL_32;
      }
      goto LABEL_14;
    }
LABEL_13:
    if ( !v9 )
      goto LABEL_15;
LABEL_14:
    v11 = (*(_DWORD *)v9)-- == 1;
    if ( !v11 )
      goto LABEL_15;
    goto LABEL_21;
  }
  ++*(_DWORD *)v9;
  if ( v8 )
  {
    v10 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v8, v9);
    v11 = (*v8)-- == 1;
    if ( v11 )
      goto LABEL_9;
    goto LABEL_13;
  }
  v10 = 0;
  v11 = (*(_DWORD *)v9)-- == 1;
  if ( !v11 )
    goto LABEL_15;
LABEL_21:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
  v12 = v6[1];
  if ( !v12 )
    goto LABEL_22;
LABEL_16:
  ++*(_DWORD *)v12;
  if ( v10 )
  {
    v13 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v10, v12);
    v11 = (*(_DWORD *)v10)-- == 1;
    if ( v11 )
      goto LABEL_18;
    goto LABEL_24;
  }
  v13 = 0;
  v11 = (*(_DWORD *)v12)-- == 1;
  if ( !v11 )
    goto LABEL_26;
LABEL_32:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
  v14 = v6[2];
  if ( !v14 )
    goto LABEL_33;
LABEL_27:
  ++*(_DWORD *)v14;
  if ( !v13 )
  {
    v15 = 0;
    v11 = (*(_DWORD *)v14)-- == 1;
    if ( !v11 )
      goto LABEL_37;
    goto LABEL_60;
  }
  v15 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v13, v14);
  v11 = (*(_DWORD *)v13)-- == 1;
  if ( !v11 )
    goto LABEL_35;
LABEL_29:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
  if ( v14 )
    goto LABEL_36;
LABEL_37:
  v16 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v17 = v320;
  if ( v320 )
    ++*v320;
  v18 = v6[3];
  if ( !v18 )
  {
    v19 = 0;
    if ( !v17 )
      goto LABEL_48;
    v11 = (*v17)-- == 1;
    if ( v11 )
      goto LABEL_42;
LABEL_46:
    if ( !v18 )
      goto LABEL_48;
LABEL_47:
    v11 = (*(_DWORD *)v18)-- == 1;
    if ( !v11 )
      goto LABEL_48;
LABEL_62:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v18 + 8) + 48LL))(v18);
    goto LABEL_48;
  }
  ++*(_DWORD *)v18;
  if ( !v17 )
  {
    v19 = 0;
    v11 = (*(_DWORD *)v18)-- == 1;
    if ( !v11 )
      goto LABEL_48;
    goto LABEL_62;
  }
  v19 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v17, v18);
  v11 = (*v17)-- == 1;
  if ( !v11 )
    goto LABEL_46;
LABEL_42:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v17 + 1) + 48LL))(v17);
  if ( v18 )
    goto LABEL_47;
LABEL_48:
  v20 = 1;
  v21 = v16(1, 1, v19);
  v22 = 0;
  v23 = v7(0, v15, 1, 0, v21, 0);
  if ( !v23 )
    goto LABEL_652;
  v24 = v322;
  v322 = (_DWORD *)v23;
  if ( v24 )
  {
    v11 = (*v24)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v24 + 1) + 48LL))();
  }
  v25 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v26 = v319;
  if ( v319 )
    ++*v319;
  v27 = *v6;
  if ( !*v6 )
  {
    v28 = 0;
    if ( !v26 )
      goto LABEL_67;
    v11 = (*v26)-- == 1;
    if ( v11 )
    {
LABEL_57:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v26 + 1) + 48LL))(v26);
      if ( !v27 )
      {
LABEL_67:
        v29 = v6[1];
        if ( v29 )
          goto LABEL_68;
LABEL_74:
        v30 = 0;
        if ( !v28 )
          goto LABEL_78;
        v11 = (*(_DWORD *)v28)-- == 1;
        if ( v11 )
        {
LABEL_70:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
          if ( !v29 )
          {
LABEL_78:
            v31 = v6[2];
            if ( v31 )
              goto LABEL_79;
LABEL_85:
            v32 = 0;
            if ( !v30 )
              goto LABEL_89;
            v11 = (*(_DWORD *)v30)-- == 1;
            if ( v11 )
              goto LABEL_81;
LABEL_87:
            if ( !v31 )
              goto LABEL_89;
LABEL_88:
            v11 = (*(_DWORD *)v31)-- == 1;
            if ( !v11 )
              goto LABEL_89;
LABEL_112:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v31 + 8) + 48LL))(v31);
            goto LABEL_89;
          }
          goto LABEL_77;
        }
LABEL_76:
        if ( !v29 )
          goto LABEL_78;
LABEL_77:
        v11 = (*(_DWORD *)v29)-- == 1;
        if ( !v11 )
          goto LABEL_78;
        goto LABEL_84;
      }
      goto LABEL_66;
    }
LABEL_65:
    if ( !v27 )
      goto LABEL_67;
LABEL_66:
    v11 = (*(_DWORD *)v27)-- == 1;
    if ( !v11 )
      goto LABEL_67;
    goto LABEL_73;
  }
  ++*(_DWORD *)v27;
  if ( v26 )
  {
    v28 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v26, v27);
    v11 = (*v26)-- == 1;
    if ( v11 )
      goto LABEL_57;
    goto LABEL_65;
  }
  v28 = 0;
  v11 = (*(_DWORD *)v27)-- == 1;
  if ( !v11 )
    goto LABEL_67;
LABEL_73:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  v29 = v6[1];
  if ( !v29 )
    goto LABEL_74;
LABEL_68:
  ++*(_DWORD *)v29;
  if ( v28 )
  {
    v30 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v28, v29);
    v11 = (*(_DWORD *)v28)-- == 1;
    if ( v11 )
      goto LABEL_70;
    goto LABEL_76;
  }
  v30 = 0;
  v11 = (*(_DWORD *)v29)-- == 1;
  if ( !v11 )
    goto LABEL_78;
LABEL_84:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
  v31 = v6[2];
  if ( !v31 )
    goto LABEL_85;
LABEL_79:
  ++*(_DWORD *)v31;
  if ( !v30 )
  {
    v32 = 0;
    v11 = (*(_DWORD *)v31)-- == 1;
    if ( !v11 )
      goto LABEL_89;
    goto LABEL_112;
  }
  v32 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v30, v31);
  v11 = (*(_DWORD *)v30)-- == 1;
  if ( !v11 )
    goto LABEL_87;
LABEL_81:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v30 + 8) + 48LL))(v30);
  if ( v31 )
    goto LABEL_88;
LABEL_89:
  v33 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v34 = v320;
  if ( v320 )
    ++*v320;
  v35 = v6[4];
  if ( !v35 )
  {
    v36 = 0;
    if ( !v34 )
      goto LABEL_100;
    v11 = (*v34)-- == 1;
    if ( v11 )
      goto LABEL_94;
LABEL_98:
    if ( !v35 )
      goto LABEL_100;
LABEL_99:
    v11 = (*(_DWORD *)v35)-- == 1;
    if ( !v11 )
      goto LABEL_100;
LABEL_114:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v35 + 8) + 48LL))(v35);
    goto LABEL_100;
  }
  ++*(_DWORD *)v35;
  if ( !v34 )
  {
    v36 = 0;
    v11 = (*(_DWORD *)v35)-- == 1;
    if ( !v11 )
      goto LABEL_100;
    goto LABEL_114;
  }
  v36 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v34, v35);
  v11 = (*v34)-- == 1;
  if ( !v11 )
    goto LABEL_98;
LABEL_94:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v34 + 1) + 48LL))(v34);
  if ( v35 )
    goto LABEL_99;
LABEL_100:
  v20 = 1;
  v37 = v33(1, 1, v36);
  v22 = 0;
  v38 = v25(0, v32, 1, 0, v37, 0);
  if ( !v38 )
    goto LABEL_652;
  v39 = v323;
  v323 = (_DWORD *)v38;
  if ( v39 )
  {
    v11 = (*v39)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v39 + 1) + 48LL))();
  }
  v40 = v322;
  if ( !v322 )
    goto LABEL_776;
  ++*v322;
  v41 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v40);
  v11 = (*v40)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v40 + 1) + 48LL))(v40);
  if ( v41 < 0 )
    goto LABEL_776;
  if ( v41 )
  {
    v42 = *(_QWORD *)(qword_1800DEEA0 + 240);
    if ( !v42 )
      goto LABEL_776;
  }
  else
  {
    v42 = *(_QWORD *)(qword_1800DEEA0 + 232);
    if ( !v42 )
      goto LABEL_776;
  }
  ++*(_DWORD *)v42;
  v43 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42);
  if ( v43 < 0 )
    goto LABEL_776;
  if ( !v43 )
  {
    v11 = (*(_DWORD *)v42)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
    v48 = v323;
    if ( !v323 )
      goto LABEL_776;
    ++*v323;
    v49 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v48);
    v11 = (*v48)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v48 + 1) + 48LL))(v48);
    if ( v49 < 0 )
      goto LABEL_776;
    if ( v49 )
    {
      v42 = *(_QWORD *)(qword_1800DEEA0 + 240);
      if ( !v42 )
        goto LABEL_776;
    }
    else
    {
      v42 = *(_QWORD *)(qword_1800DEEA0 + 232);
      if ( !v42 )
        goto LABEL_776;
    }
    ++*(_DWORD *)v42;
    v50 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42);
    if ( v50 < 0 )
      goto LABEL_776;
    if ( !v50 )
    {
      v11 = (*(_DWORD *)v42)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
      v51 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v52 = v322;
      if ( v322 )
        ++*v322;
      v53 = v6[2];
      if ( v53 )
      {
        ++*(_DWORD *)v53;
        if ( !v52 )
        {
          v54 = 0;
LABEL_227:
          v11 = (*(_DWORD *)v53)-- == 1;
          if ( v11 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v53 + 8) + 48LL))(v53);
LABEL_229:
          v79 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
          v80 = (_DWORD *)v6[5];
          if ( v80 )
            ++*v80;
          v81 = v79(1, 1);
          v22 = 0;
          v82 = v51(0, v54, 1, 0, v81, 0);
          if ( !v82 )
            goto LABEL_369;
          v83 = v82;
          v84 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v82);
          v11 = (*(_DWORD *)v83)-- == 1;
          if ( v11 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v83 + 8) + 48LL))(v83);
          if ( v84 < 0 )
            goto LABEL_395;
          if ( v84 )
          {
            v42 = *(_QWORD *)(qword_1800DEEA0 + 240);
            if ( !v42 )
              goto LABEL_395;
          }
          else
          {
            v42 = *(_QWORD *)(qword_1800DEEA0 + 232);
            if ( !v42 )
              goto LABEL_395;
          }
          ++*(_DWORD *)v42;
          v85 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42);
          if ( v85 < 0 )
            goto LABEL_395;
          if ( v85 )
            goto LABEL_118;
          v11 = (*(_DWORD *)v42)-- == 1;
          if ( v11 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
          v86 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
          v87 = v323;
          if ( v323 )
            ++*v323;
          v88 = v6[2];
          if ( v88 )
          {
            ++*(_DWORD *)v88;
            if ( !v87 )
            {
              v89 = 0;
LABEL_358:
              v11 = (*(_DWORD *)v88)-- == 1;
              if ( v11 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v88 + 8) + 48LL))(v88);
LABEL_360:
              v125 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
              v126 = (_DWORD *)v6[5];
              if ( v126 )
                ++*v126;
              v127 = v125(1, 1);
              v22 = 0;
              v128 = v86(0, v89, 1, 0, v127, 0);
              if ( v128 )
              {
                v129 = v128;
                v130 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v128);
                v11 = (*(_DWORD *)v129)-- == 1;
                if ( v11 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v129 + 8) + 48LL))(v129);
                if ( v130 >= 0 )
                {
                  if ( v130 )
                  {
                    v42 = *(_QWORD *)(qword_1800DEEA0 + 240);
                    if ( !v42 )
                      goto LABEL_395;
                  }
                  else
                  {
                    v42 = *(_QWORD *)(qword_1800DEEA0 + 232);
                    if ( !v42 )
                      goto LABEL_395;
                  }
                  ++*(_DWORD *)v42;
                  if ( (*(int (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42) < 0 )
                    goto LABEL_395;
                  goto LABEL_118;
                }
LABEL_395:
                v22 = 0;
                v20 = 1;
                v131 = v319;
                if ( v319 )
                  goto LABEL_653;
LABEL_777:
                v216 = v320;
                if ( !v320 )
                  goto LABEL_780;
                goto LABEL_778;
              }
LABEL_369:
              v20 = 1;
              v131 = v319;
              if ( v319 )
                goto LABEL_653;
              goto LABEL_777;
            }
            v89 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v87, v88);
            v11 = (*v87)-- == 1;
            if ( v11 )
            {
LABEL_248:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v87 + 1) + 48LL))(v87);
              if ( !v88 )
                goto LABEL_360;
              goto LABEL_358;
            }
          }
          else
          {
            v89 = 0;
            if ( !v87 )
              goto LABEL_360;
            v11 = (*v87)-- == 1;
            if ( v11 )
              goto LABEL_248;
          }
          if ( !v88 )
            goto LABEL_360;
          goto LABEL_358;
        }
        v54 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v52, v53);
        v11 = (*v52)-- == 1;
        if ( v11 )
        {
LABEL_152:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v52 + 1) + 48LL))(v52);
          if ( !v53 )
            goto LABEL_229;
          goto LABEL_227;
        }
      }
      else
      {
        v54 = 0;
        if ( !v52 )
          goto LABEL_229;
        v11 = (*v52)-- == 1;
        if ( v11 )
          goto LABEL_152;
      }
      if ( !v53 )
        goto LABEL_229;
      goto LABEL_227;
    }
  }
LABEL_118:
  v44 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v42);
  v11 = (*(_DWORD *)v42)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
  if ( v44 == -1 )
    goto LABEL_776;
  if ( v44 )
  {
LABEL_649:
    v22 = (_DWORD *)v6[6];
    if ( !v22 )
    {
LABEL_651:
      v20 = 2 - (v22 == 0);
      goto LABEL_652;
    }
LABEL_650:
    ++*v22;
    goto LABEL_651;
  }
  v45 = v322;
  if ( v322 )
    ++*v322;
  v46 = v6[5];
  if ( !v46 )
  {
    v47 = 0;
    if ( !v45 )
      goto LABEL_157;
    v11 = (*v45)-- == 1;
    if ( v11 )
    {
LABEL_127:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v45 + 1) + 48LL))(v45);
      if ( !v46 )
        goto LABEL_157;
      goto LABEL_155;
    }
LABEL_140:
    if ( !v46 )
      goto LABEL_157;
    goto LABEL_155;
  }
  ++*(_DWORD *)v46;
  if ( v45 )
  {
    v47 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v45, v46);
    v11 = (*v45)-- == 1;
    if ( v11 )
      goto LABEL_127;
    goto LABEL_140;
  }
  v47 = 0;
LABEL_155:
  v11 = (*(_DWORD *)v46)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
LABEL_157:
  v55 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 144);
  v56 = (_DWORD *)v6[7];
  if ( v56 )
    ++*v56;
  v57 = v55(v56, 30);
  v58 = v57;
  if ( v47 && v57 )
  {
    v59 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 392))(v47, v57);
    v11 = (*(_DWORD *)v47)-- == 1;
    if ( v11 )
LABEL_165:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v47 + 8) + 48LL))(v47);
  }
  else
  {
    v59 = 0;
    if ( v47 )
    {
      v11 = (*(_DWORD *)v47)-- == 1;
      if ( v11 )
        goto LABEL_165;
    }
  }
  if ( v58 )
  {
    v11 = (*(_DWORD *)v58)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
  }
  if ( !v59 )
    goto LABEL_776;
  v60 = v324;
  v324 = (_DWORD *)v59;
  if ( v60 )
  {
    v11 = (*v60)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v60 + 1) + 48LL))();
  }
  v61 = v323;
  if ( v323 )
    ++*v323;
  v62 = v6[5];
  if ( !v62 )
  {
    v63 = 0;
    if ( !v61 )
      goto LABEL_187;
    v11 = (*v61)-- == 1;
    if ( v11 )
    {
LABEL_178:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v61 + 1) + 48LL))(v61);
      if ( !v62 )
        goto LABEL_187;
      goto LABEL_185;
    }
LABEL_182:
    if ( !v62 )
      goto LABEL_187;
    goto LABEL_185;
  }
  ++*(_DWORD *)v62;
  if ( v61 )
  {
    v63 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v61, v62);
    v11 = (*v61)-- == 1;
    if ( v11 )
      goto LABEL_178;
    goto LABEL_182;
  }
  v63 = 0;
LABEL_185:
  v11 = (*(_DWORD *)v62)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
LABEL_187:
  v64 = *(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 144);
  v65 = (_DWORD *)v6[7];
  if ( v65 )
    ++*v65;
  v66 = v64(v65, 30);
  v67 = v66;
  if ( v63 && v66 )
  {
    v68 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 392))(v63, v66);
    v11 = (*(_DWORD *)v63)-- == 1;
    if ( v11 )
LABEL_195:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v63 + 8) + 48LL))(v63);
  }
  else
  {
    v68 = 0;
    if ( v63 )
    {
      v11 = (*(_DWORD *)v63)-- == 1;
      if ( v11 )
        goto LABEL_195;
    }
  }
  if ( v67 )
  {
    v11 = (*(_DWORD *)v67)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
  }
  if ( !v68 )
    goto LABEL_776;
  v69 = v325;
  v325 = (_DWORD *)v68;
  if ( v69 )
  {
    v11 = (*v69)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v69 + 1) + 48LL))();
  }
  v70 = v321;
  if ( !v321 )
    goto LABEL_776;
  ++*v321;
  v71 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v70);
  v11 = (*v70)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v70 + 1) + 48LL))(v70);
  if ( v71 < 0 )
    goto LABEL_776;
  if ( v71 )
  {
    v72 = *(_QWORD *)(qword_1800DEEA0 + 240);
    if ( !v72 )
      goto LABEL_776;
  }
  else
  {
    v72 = *(_QWORD *)(qword_1800DEEA0 + 232);
    if ( !v72 )
      goto LABEL_776;
  }
  ++*(_DWORD *)v72;
  v73 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v72);
  if ( v73 < 0 )
    goto LABEL_776;
  if ( !v73 )
    goto LABEL_277;
  v11 = (*(_DWORD *)v72)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
  v74 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v75 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_1800DEEA0 + 64);
  v76 = v324;
  if ( v324 )
    ++*v324;
  v77 = v6[2];
  if ( !v77 )
  {
    v78 = 0;
    if ( !v76 )
      goto LABEL_257;
    v11 = (*v76)-- == 1;
    if ( v11 )
    {
LABEL_220:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v76 + 1) + 48LL))(v76);
      if ( !v77 )
        goto LABEL_257;
      goto LABEL_255;
    }
LABEL_252:
    if ( !v77 )
      goto LABEL_257;
    goto LABEL_255;
  }
  ++*(_DWORD *)v77;
  if ( v76 )
  {
    v78 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v76, v77);
    v11 = (*v76)-- == 1;
    if ( v11 )
      goto LABEL_220;
    goto LABEL_252;
  }
  v78 = 0;
LABEL_255:
  v11 = (*(_DWORD *)v77)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v77 + 8) + 48LL))(v77);
LABEL_257:
  v90 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
  v91 = (_DWORD *)v6[8];
  if ( v91 )
    ++*v91;
  v92 = v90(1, 1);
  v93 = v74(0, v78, 1, 0, v92, 0);
  v94 = v320;
  if ( v320 )
    ++*v320;
  v95 = v6[8];
  if ( !v95 )
  {
    v96 = 0;
    if ( !v94 )
      goto LABEL_273;
    v11 = (*v94)-- == 1;
    if ( v11 )
      goto LABEL_264;
LABEL_268:
    if ( !v95 )
      goto LABEL_273;
    goto LABEL_271;
  }
  ++*(_DWORD *)v95;
  if ( v94 )
  {
    v96 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v94, v95);
    v11 = (*v94)-- == 1;
    if ( v11 )
    {
LABEL_264:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v94 + 1) + 48LL))(v94);
      if ( !v95 )
        goto LABEL_273;
      goto LABEL_271;
    }
    goto LABEL_268;
  }
  v96 = 0;
LABEL_271:
  v11 = (*(_DWORD *)v95)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v95 + 8) + 48LL))(v95);
LABEL_273:
  v97 = v75(v316, 3, v93, v96);
  if ( !v97 )
    goto LABEL_395;
  v72 = v97;
  v98 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v97);
  if ( v98 < 0 )
    goto LABEL_395;
  if ( v98 )
    goto LABEL_276;
  v11 = (*(_DWORD *)v72)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
  v104 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v105 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_1800DEEA0 + 64);
  v106 = v325;
  if ( v325 )
    ++*v325;
  v107 = v6[2];
  if ( !v107 )
  {
    v108 = 0;
    if ( !v106 )
      goto LABEL_374;
    v11 = (*v106)-- == 1;
    if ( v11 )
    {
LABEL_295:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v106 + 1) + 48LL))(v106);
      if ( !v107 )
        goto LABEL_374;
      goto LABEL_372;
    }
LABEL_346:
    if ( !v107 )
      goto LABEL_374;
    goto LABEL_372;
  }
  ++*(_DWORD *)v107;
  if ( v106 )
  {
    v108 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v106, v107);
    v11 = (*v106)-- == 1;
    if ( v11 )
      goto LABEL_295;
    goto LABEL_346;
  }
  v108 = 0;
LABEL_372:
  v11 = (*(_DWORD *)v107)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v107 + 8) + 48LL))(v107);
LABEL_374:
  v132 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
  v133 = (_DWORD *)v6[8];
  if ( v133 )
    ++*v133;
  v134 = v132(1, 1);
  v135 = v104(0, v108, 1, 0, v134, 0);
  v136 = v320;
  if ( v320 )
    ++*v320;
  v137 = v6[8];
  if ( !v137 )
  {
    v138 = 0;
    if ( !v136 )
      goto LABEL_390;
    v11 = (*v136)-- == 1;
    if ( v11 )
      goto LABEL_381;
LABEL_385:
    if ( !v137 )
      goto LABEL_390;
    goto LABEL_388;
  }
  ++*(_DWORD *)v137;
  if ( v136 )
  {
    v138 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v136, v137);
    v11 = (*v136)-- == 1;
    if ( v11 )
    {
LABEL_381:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v136 + 1) + 48LL))(v136);
      if ( !v137 )
        goto LABEL_390;
      goto LABEL_388;
    }
    goto LABEL_385;
  }
  v138 = 0;
LABEL_388:
  v11 = (*(_DWORD *)v137)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v137 + 8) + 48LL))(v137);
LABEL_390:
  v139 = v105(v316, 3, v135, v138);
  if ( !v139 )
    goto LABEL_395;
  v72 = v139;
  if ( (*(int (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v139) < 0 )
    goto LABEL_395;
LABEL_276:
  if ( (*(int (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v72) < 0 )
    goto LABEL_395;
LABEL_277:
  v99 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v72);
  v11 = (*(_DWORD *)v72)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
  if ( v99 == -1 )
    goto LABEL_776;
  if ( v99 )
    goto LABEL_649;
  v100 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_1800DEEA0 + 64);
  v101 = v322;
  if ( v322 )
    ++*v322;
  v102 = v6[9];
  if ( !v102 )
  {
    v103 = 0;
    if ( !v101 )
      goto LABEL_304;
    v11 = (*v101)-- == 1;
    if ( v11 )
    {
LABEL_286:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v101 + 1) + 48LL))(v101);
      if ( !v102 )
        goto LABEL_304;
      goto LABEL_302;
    }
LABEL_299:
    if ( !v102 )
      goto LABEL_304;
    goto LABEL_302;
  }
  ++*(_DWORD *)v102;
  if ( v101 )
  {
    v103 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v101, v102);
    v11 = (*v101)-- == 1;
    if ( v11 )
      goto LABEL_286;
    goto LABEL_299;
  }
  v103 = 0;
LABEL_302:
  v11 = (*(_DWORD *)v102)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v102 + 8) + 48LL))(v102);
LABEL_304:
  v109 = v319;
  if ( v319 )
    ++*v319;
  v110 = *v6;
  if ( !*v6 )
  {
    v111 = 0;
    if ( !v109 )
      goto LABEL_318;
    v11 = (*v109)-- == 1;
    if ( v11 )
    {
LABEL_309:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v109 + 1) + 48LL))(v109);
      if ( !v110 )
        goto LABEL_318;
      goto LABEL_316;
    }
LABEL_313:
    if ( !v110 )
      goto LABEL_318;
    goto LABEL_316;
  }
  ++*(_DWORD *)v110;
  if ( v109 )
  {
    v111 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v109, v110);
    v11 = (*v109)-- == 1;
    if ( v11 )
      goto LABEL_309;
    goto LABEL_313;
  }
  v111 = 0;
LABEL_316:
  v11 = (*(_DWORD *)v110)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v110 + 8) + 48LL))(v110);
LABEL_318:
  v112 = v6[10];
  if ( !v112 )
  {
    v113 = 0;
    if ( !v111 )
      goto LABEL_330;
    v11 = (*(_DWORD *)v111)-- == 1;
    if ( v11 )
      goto LABEL_321;
LABEL_325:
    if ( !v112 )
      goto LABEL_330;
    goto LABEL_328;
  }
  ++*(_DWORD *)v112;
  if ( v111 )
  {
    v113 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v111, v112);
    v11 = (*(_DWORD *)v111)-- == 1;
    if ( v11 )
    {
LABEL_321:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v111 + 8) + 48LL))(v111);
      if ( !v112 )
        goto LABEL_330;
      goto LABEL_328;
    }
    goto LABEL_325;
  }
  v113 = 0;
LABEL_328:
  v11 = (*(_DWORD *)v112)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v112 + 8) + 48LL))(v112);
LABEL_330:
  v114 = v100(v316, 6, v103, v113);
  if ( !v114 )
    goto LABEL_776;
  v115 = v114;
  v116 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v114);
  if ( v116 < 0 )
    goto LABEL_776;
  if ( !v116 )
  {
    v11 = (*(_DWORD *)v115)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v115 + 8) + 48LL))(v115);
    v121 = *(__int64 (__fastcall **)(char *, __int64, __int64, __int64))(qword_1800DEEA0 + 64);
    v122 = v323;
    if ( v323 )
      ++*v323;
    v123 = v6[9];
    if ( v123 )
    {
      ++*(_DWORD *)v123;
      if ( !v122 )
      {
        v124 = 0;
LABEL_416:
        v11 = (*(_DWORD *)v123)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v123 + 8) + 48LL))(v123);
LABEL_418:
        v148 = v319;
        if ( v319 )
          ++*v319;
        v149 = *v6;
        if ( *v6 )
        {
          ++*(_DWORD *)v149;
          if ( !v148 )
          {
            v150 = 0;
LABEL_430:
            v11 = (*(_DWORD *)v149)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v149 + 8) + 48LL))(v149);
LABEL_432:
            v151 = v6[10];
            if ( v151 )
            {
              ++*(_DWORD *)v151;
              if ( !v150 )
              {
                v152 = 0;
LABEL_442:
                v11 = (*(_DWORD *)v151)-- == 1;
                if ( v11 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v151 + 8) + 48LL))(v151);
LABEL_444:
                v153 = v121(v316, 6, v124, v152);
                if ( !v153 )
                  goto LABEL_776;
                v115 = v153;
                if ( (*(int (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v153) < 0 )
                  goto LABEL_776;
                goto LABEL_333;
              }
              v152 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v150, v151);
              v11 = (*(_DWORD *)v150)-- == 1;
              if ( v11 )
              {
LABEL_435:
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v150 + 8) + 48LL))(v150);
                if ( !v151 )
                  goto LABEL_444;
                goto LABEL_442;
              }
            }
            else
            {
              v152 = 0;
              if ( !v150 )
                goto LABEL_444;
              v11 = (*(_DWORD *)v150)-- == 1;
              if ( v11 )
                goto LABEL_435;
            }
            if ( !v151 )
              goto LABEL_444;
            goto LABEL_442;
          }
          v150 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v148, v149);
          v11 = (*v148)-- == 1;
          if ( v11 )
          {
LABEL_423:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v148 + 1) + 48LL))(v148);
            if ( !v149 )
              goto LABEL_432;
            goto LABEL_430;
          }
        }
        else
        {
          v150 = 0;
          if ( !v148 )
            goto LABEL_432;
          v11 = (*v148)-- == 1;
          if ( v11 )
            goto LABEL_423;
        }
        if ( !v149 )
          goto LABEL_432;
        goto LABEL_430;
      }
      v124 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v122, v123);
      v11 = (*v122)-- == 1;
      if ( v11 )
      {
LABEL_355:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v122 + 1) + 48LL))(v122);
        if ( !v123 )
          goto LABEL_418;
        goto LABEL_416;
      }
    }
    else
    {
      v124 = 0;
      if ( !v122 )
        goto LABEL_418;
      v11 = (*v122)-- == 1;
      if ( v11 )
        goto LABEL_355;
    }
    if ( !v123 )
      goto LABEL_418;
    goto LABEL_416;
  }
LABEL_333:
  v117 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v115);
  v11 = (*(_DWORD *)v115)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v115 + 8) + 48LL))(v115);
  if ( v117 == -1 )
    goto LABEL_776;
  if ( v117 )
    goto LABEL_649;
  v118 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v119 = v6[11];
  if ( v119 )
  {
    ++*(_DWORD *)v119;
    v120 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v316, v119, 1);
    v11 = (*(_DWORD *)v119)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v119 + 8) + 48LL))(v119);
  }
  else
  {
    v120 = 0;
  }
  v140 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v141 = v321;
  if ( !v321 )
    goto LABEL_414;
  ++*v321;
  v142 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v141);
  v11 = (*v141)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v141 + 1) + 48LL))(v141);
  if ( v142 == -1 )
  {
LABEL_414:
    v147 = 0;
    goto LABEL_473;
  }
  if ( !v142 )
  {
    v143 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v144 = v324;
    if ( v324 )
      ++*v324;
    v145 = v6[2];
    if ( v145 )
    {
      ++*(_DWORD *)v145;
      if ( !v144 )
      {
        v146 = 0;
        goto LABEL_463;
      }
      v146 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v144, v145);
      v11 = (*v144)-- == 1;
      if ( v11 )
        goto LABEL_412;
    }
    else
    {
      v146 = 0;
      if ( !v144 )
      {
LABEL_465:
        v156 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
        v157 = (_DWORD *)v6[12];
        if ( v157 )
          ++*v157;
        v158 = (_DWORD *)v6[13];
        if ( v158 )
          ++*v158;
        v159 = v156(1, 2);
        v147 = v143(0, v146, 1, 0, v159, 0);
        goto LABEL_473;
      }
      v11 = (*v144)-- == 1;
      if ( v11 )
      {
LABEL_412:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v144 + 1) + 48LL))(v144);
        if ( !v145 )
          goto LABEL_465;
LABEL_463:
        v11 = (*(_DWORD *)v145)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v145 + 8) + 48LL))(v145);
        goto LABEL_465;
      }
    }
    if ( !v145 )
      goto LABEL_465;
    goto LABEL_463;
  }
  v154 = v320;
  if ( v320 )
    ++*v320;
  v155 = v6[12];
  if ( !v155 )
  {
    v147 = 0;
    if ( !v154 )
      goto LABEL_473;
    v11 = (*v154)-- == 1;
    if ( v11 )
    {
LABEL_452:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v154 + 1) + 48LL))(v154);
      if ( !v155 )
        goto LABEL_473;
      goto LABEL_471;
    }
LABEL_460:
    if ( !v155 )
      goto LABEL_473;
    goto LABEL_471;
  }
  ++*(_DWORD *)v155;
  if ( v154 )
  {
    v147 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v154, v155);
    v11 = (*v154)-- == 1;
    if ( v11 )
      goto LABEL_452;
    goto LABEL_460;
  }
  v147 = 0;
LABEL_471:
  v11 = (*(_DWORD *)v155)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v155 + 8) + 48LL))(v155);
LABEL_473:
  v20 = 1;
  v160 = v140(1, 1, v147);
  v22 = 0;
  v161 = (_DWORD *)v118(0, v120, 1, 0, v160, 0);
  if ( !v161 )
    goto LABEL_652;
  v162 = v326;
  v326 = v161;
  if ( v162 )
  {
    v11 = (*v162)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v162 + 1) + 48LL))();
    v161 = v326;
    v163 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_1800DEEA0 + 64);
    if ( !v326 )
    {
      v161 = 0;
      v164 = (_DWORD *)v6[13];
      if ( !v164 )
        goto LABEL_483;
      goto LABEL_482;
    }
  }
  else
  {
    v163 = *(__int64 (__fastcall **)(char *, __int64, _DWORD *))(qword_1800DEEA0 + 64);
  }
  ++*v161;
  v164 = (_DWORD *)v6[13];
  if ( v164 )
LABEL_482:
    ++*v164;
LABEL_483:
  v20 = 1;
  v165 = v163(v316, 1, v161);
  if ( !v165 )
    goto LABEL_776;
  v166 = v165;
  v167 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v165);
  v11 = (*(_DWORD *)v166)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v166 + 8) + 48LL))(v166);
  if ( v167 == -1 )
    goto LABEL_776;
  if ( v167 )
    goto LABEL_649;
  v304 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v168 = v319;
  if ( v319 )
    ++*v319;
  v169 = *v6;
  if ( !*v6 )
  {
    v170 = 0;
    if ( !v168 )
      goto LABEL_502;
    v11 = (*v168)-- == 1;
    if ( v11 )
    {
LABEL_493:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v168 + 1) + 48LL))(v168);
      if ( !v169 )
        goto LABEL_502;
      goto LABEL_500;
    }
LABEL_497:
    if ( !v169 )
      goto LABEL_502;
    goto LABEL_500;
  }
  ++*(_DWORD *)v169;
  if ( v168 )
  {
    v170 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v168, v169);
    v11 = (*v168)-- == 1;
    if ( v11 )
      goto LABEL_493;
    goto LABEL_497;
  }
  v170 = 0;
LABEL_500:
  v11 = (*(_DWORD *)v169)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v169 + 8) + 48LL))(v169);
LABEL_502:
  v171 = v6[14];
  if ( !v171 )
  {
    v299 = 0;
    if ( !v170 )
      goto LABEL_514;
    v11 = (*(_DWORD *)v170)-- == 1;
    if ( v11 )
    {
LABEL_505:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v170 + 8) + 48LL))(v170);
      if ( !v171 )
        goto LABEL_514;
      goto LABEL_512;
    }
LABEL_509:
    if ( !v171 )
      goto LABEL_514;
    goto LABEL_512;
  }
  ++*(_DWORD *)v171;
  if ( v170 )
  {
    v299 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v170, v171);
    v11 = (*(_DWORD *)v170)-- == 1;
    if ( v11 )
      goto LABEL_505;
    goto LABEL_509;
  }
  v299 = 0;
LABEL_512:
  v11 = (*(_DWORD *)v171)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v171 + 8) + 48LL))(v171);
LABEL_514:
  v172 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64, _DWORD *))(qword_1800DEEA0 + 40);
  v173 = v320;
  if ( v320 )
    ++*v320;
  v174 = v6[3];
  if ( !v174 )
  {
    v175 = 0;
    if ( !v173 )
      goto LABEL_528;
    v11 = (*v173)-- == 1;
    if ( v11 )
    {
LABEL_519:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v173 + 1) + 48LL))(v173);
      if ( !v174 )
        goto LABEL_528;
      goto LABEL_526;
    }
LABEL_523:
    if ( !v174 )
      goto LABEL_528;
    goto LABEL_526;
  }
  ++*(_DWORD *)v174;
  if ( v173 )
  {
    v175 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v173, v174);
    v11 = (*v173)-- == 1;
    if ( v11 )
      goto LABEL_519;
    goto LABEL_523;
  }
  v175 = 0;
LABEL_526:
  v11 = (*(_DWORD *)v174)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v174 + 8) + 48LL))(v174);
LABEL_528:
  v176 = v320;
  if ( v320 )
    ++*v320;
  v177 = v6[4];
  if ( !v177 )
  {
    v178 = 0;
    if ( !v176 )
      goto LABEL_542;
    v11 = (*v176)-- == 1;
    if ( v11 )
    {
LABEL_533:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v176 + 1) + 48LL))(v176);
      if ( !v177 )
        goto LABEL_542;
      goto LABEL_540;
    }
LABEL_537:
    if ( !v177 )
      goto LABEL_542;
    goto LABEL_540;
  }
  ++*(_DWORD *)v177;
  if ( v176 )
  {
    v178 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v176, v177);
    v11 = (*v176)-- == 1;
    if ( v11 )
      goto LABEL_533;
    goto LABEL_537;
  }
  v178 = 0;
LABEL_540:
  v11 = (*(_DWORD *)v177)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v177 + 8) + 48LL))(v177);
LABEL_542:
  v179 = v320;
  if ( v320 )
    ++*v320;
  v180 = v6[8];
  if ( !v180 )
  {
    v181 = 0;
    if ( !v179 )
      goto LABEL_556;
    v11 = (*v179)-- == 1;
    if ( v11 )
    {
LABEL_547:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v179 + 1) + 48LL))(v179);
      if ( !v180 )
        goto LABEL_556;
      goto LABEL_554;
    }
LABEL_551:
    if ( !v180 )
      goto LABEL_556;
    goto LABEL_554;
  }
  ++*(_DWORD *)v180;
  if ( v179 )
  {
    v181 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v179, v180);
    v11 = (*v179)-- == 1;
    if ( v11 )
      goto LABEL_547;
    goto LABEL_551;
  }
  v181 = 0;
LABEL_554:
  v11 = (*(_DWORD *)v180)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v180 + 8) + 48LL))(v180);
LABEL_556:
  v182 = v326;
  if ( v326 )
    ++*v326;
  v20 = 1;
  v183 = v172(1, 4, v175, v178, v181, v182);
  v22 = 0;
  v184 = v304(0, v299, 1, 0, v183, 0);
  if ( !v184 )
    goto LABEL_652;
  v185 = v184;
  v186 = v327;
  v327 = v184;
  if ( v186 )
  {
    v11 = (*(_DWORD *)v186)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*(_QWORD *)(v186 + 8) + 48LL))();
    v185 = v327;
    if ( !v327 )
      goto LABEL_776;
  }
  ++*(_DWORD *)v185;
  v187 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v185);
  v11 = (*(_DWORD *)v185)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v185 + 8) + 48LL))(v185);
  if ( v187 < 0 )
    goto LABEL_776;
  if ( v187 )
  {
    v188 = *(_QWORD *)(qword_1800DEEA0 + 240);
    if ( !v188 )
      goto LABEL_776;
  }
  else
  {
    v188 = *(_QWORD *)(qword_1800DEEA0 + 232);
    if ( !v188 )
      goto LABEL_776;
  }
  ++*(_DWORD *)v188;
  v189 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v188);
  v11 = (*(_DWORD *)v188)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v188 + 8) + 48LL))(v188);
  if ( v189 == -1 )
    goto LABEL_776;
  v305 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  if ( v189 )
  {
    v190 = v6[15];
    if ( v190 )
    {
      ++*(_DWORD *)v190;
      v191 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v316, v190, 1);
      v11 = (*(_DWORD *)v190)-- == 1;
      if ( v11 )
      {
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v190 + 8) + 48LL))(v190);
        v192 = v6[16];
        if ( !v192 )
          goto LABEL_577;
        goto LABEL_590;
      }
    }
    else
    {
      v191 = 0;
    }
    v192 = v6[16];
    if ( !v192 )
    {
LABEL_577:
      v308 = 0;
      if ( !v191 )
        goto LABEL_597;
      v11 = (*(_DWORD *)v191)-- == 1;
      if ( !v11 )
        goto LABEL_579;
      goto LABEL_592;
    }
LABEL_590:
    ++*(_DWORD *)v192;
    if ( !v191 )
    {
      v308 = 0;
LABEL_595:
      v11 = (*(_DWORD *)v192)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v192 + 8) + 48LL))(v192);
LABEL_597:
      v313 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
      v196 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
      v310 = (__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *))v196;
      v300 = (_DWORD *)v6[17];
      if ( v300 )
      {
        ++*v300;
        v196 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
      }
      v197 = v320;
      if ( v320 )
        ++*v320;
      v198 = v6[3];
      if ( v198 )
      {
        ++*(_DWORD *)v198;
        if ( !v197 )
        {
          v199 = 0;
LABEL_611:
          v11 = (*(_DWORD *)v198)-- == 1;
          if ( v11 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v198 + 8) + 48LL))(v198);
LABEL_613:
          v328 = v196(0, v199, 0xFFFFFFFFLL, 0);
          v200 = (_DWORD *)v6[18];
          if ( v200 )
            ++*v200;
          v201 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
          v202 = v320;
          if ( v320 )
            ++*v320;
          v203 = v6[4];
          if ( v203 )
          {
            ++*(_DWORD *)v203;
            if ( !v202 )
            {
              v204 = 0;
LABEL_627:
              v11 = (*(_DWORD *)v203)-- == 1;
              if ( v11 )
                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v203 + 8) + 48LL))(v203);
LABEL_629:
              v205 = v201(0, v204, 0xFFFFFFFFLL, 0);
              v206 = (_DWORD *)v6[19];
              if ( v206 )
                ++*v206;
              v207 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
              v208 = v320;
              if ( v320 )
                ++*v320;
              v209 = v6[8];
              if ( v209 )
              {
                ++*(_DWORD *)v209;
                if ( !v208 )
                {
                  v210 = 0;
LABEL_643:
                  v11 = (*(_DWORD *)v209)-- == 1;
                  if ( v11 )
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v209 + 8) + 48LL))(v209);
LABEL_645:
                  v211 = v207(0, v210, 0xFFFFFFFFLL, 0);
                  v212 = (_DWORD *)v6[20];
                  if ( v212 )
                    ++*v212;
                  v213 = v310(7, v300, v328, v200, v205, v206, v211, v212);
                  v20 = 1;
                  v214 = v313(1, 1, v213);
                  v22 = 0;
                  v215 = v305(0, v308, 1, 0, v214, 0);
                  if ( v215 )
                  {
                    v11 = (*(_DWORD *)v215)-- == 1;
                    if ( v11 )
                    {
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v215 + 8) + 48LL))(v215);
                      v22 = (_DWORD *)v6[6];
                      if ( !v22 )
                        goto LABEL_651;
                      goto LABEL_650;
                    }
                    goto LABEL_649;
                  }
LABEL_652:
                  v131 = v319;
                  if ( !v319 )
                    goto LABEL_777;
                  goto LABEL_653;
                }
                v210 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v208, v209);
                v11 = (*v208)-- == 1;
                if ( v11 )
                {
LABEL_636:
                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v208 + 1) + 48LL))(v208);
                  if ( !v209 )
                    goto LABEL_645;
                  goto LABEL_643;
                }
              }
              else
              {
                v210 = 0;
                if ( !v208 )
                  goto LABEL_645;
                v11 = (*v208)-- == 1;
                if ( v11 )
                  goto LABEL_636;
              }
              if ( !v209 )
                goto LABEL_645;
              goto LABEL_643;
            }
            v204 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v202, v203);
            v11 = (*v202)-- == 1;
            if ( v11 )
            {
LABEL_620:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v202 + 1) + 48LL))(v202);
              if ( !v203 )
                goto LABEL_629;
              goto LABEL_627;
            }
          }
          else
          {
            v204 = 0;
            if ( !v202 )
              goto LABEL_629;
            v11 = (*v202)-- == 1;
            if ( v11 )
              goto LABEL_620;
          }
          if ( !v203 )
            goto LABEL_629;
          goto LABEL_627;
        }
        v199 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v197, v198);
        v11 = (*v197)-- == 1;
        if ( v11 )
        {
LABEL_604:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v197 + 1) + 48LL))(v197);
          if ( !v198 )
            goto LABEL_613;
          goto LABEL_611;
        }
      }
      else
      {
        v199 = 0;
        if ( !v197 )
          goto LABEL_613;
        v11 = (*v197)-- == 1;
        if ( v11 )
          goto LABEL_604;
      }
      if ( !v198 )
        goto LABEL_613;
      goto LABEL_611;
    }
    v308 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v191, v192);
    v11 = (*(_DWORD *)v191)-- == 1;
    if ( !v11 )
    {
LABEL_579:
      if ( !v192 )
        goto LABEL_597;
      goto LABEL_595;
    }
LABEL_592:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v191 + 8) + 48LL))(v191);
    if ( !v192 )
      goto LABEL_597;
    goto LABEL_595;
  }
  v193 = v319;
  if ( v319 )
    ++*v319;
  v194 = *v6;
  if ( !*v6 )
  {
    v195 = 0;
    if ( !v193 )
      goto LABEL_665;
    v11 = (*v193)-- == 1;
    if ( v11 )
    {
LABEL_586:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v193 + 1) + 48LL))(v193);
      if ( !v194 )
        goto LABEL_665;
      goto LABEL_663;
    }
LABEL_660:
    if ( !v194 )
      goto LABEL_665;
    goto LABEL_663;
  }
  ++*(_DWORD *)v194;
  if ( v193 )
  {
    v195 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v193, v194);
    v11 = (*v193)-- == 1;
    if ( v11 )
      goto LABEL_586;
    goto LABEL_660;
  }
  v195 = 0;
LABEL_663:
  v11 = (*(_DWORD *)v194)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v194 + 8) + 48LL))(v194);
LABEL_665:
  v217 = v6[21];
  if ( !v217 )
  {
    v218 = 0;
    if ( !v195 )
      goto LABEL_677;
    v11 = (*(_DWORD *)v195)-- == 1;
    if ( v11 )
    {
LABEL_668:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v195 + 8) + 48LL))(v195);
      if ( !v217 )
        goto LABEL_677;
      goto LABEL_675;
    }
LABEL_672:
    if ( !v217 )
      goto LABEL_677;
    goto LABEL_675;
  }
  ++*(_DWORD *)v217;
  if ( v195 )
  {
    v218 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v195, v217);
    v11 = (*(_DWORD *)v195)-- == 1;
    if ( v11 )
      goto LABEL_668;
    goto LABEL_672;
  }
  v218 = 0;
LABEL_675:
  v11 = (*(_DWORD *)v217)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v217 + 8) + 48LL))(v217);
LABEL_677:
  v219 = v6[22];
  if ( !v219 )
  {
    v314 = 0;
    if ( !v218 )
      goto LABEL_689;
    v11 = (*(_DWORD *)v218)-- == 1;
    if ( v11 )
    {
LABEL_680:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v218 + 8) + 48LL))(v218);
      if ( !v219 )
        goto LABEL_689;
      goto LABEL_687;
    }
LABEL_684:
    if ( !v219 )
      goto LABEL_689;
    goto LABEL_687;
  }
  ++*(_DWORD *)v219;
  if ( v218 )
  {
    v314 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v218, v219);
    v11 = (*(_DWORD *)v218)-- == 1;
    if ( v11 )
      goto LABEL_680;
    goto LABEL_684;
  }
  v314 = 0;
LABEL_687:
  v11 = (*(_DWORD *)v219)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v219 + 8) + 48LL))(v219);
LABEL_689:
  v301 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 40);
  v220 = (_DWORD *)v6[3];
  if ( v220 )
    ++*v220;
  v221 = v320;
  if ( v320 )
    ++*v320;
  v222 = v6[3];
  if ( !v222 )
  {
    v311 = 0;
    if ( !v221 )
      goto LABEL_705;
    v11 = (*v221)-- == 1;
    if ( v11 )
    {
LABEL_696:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v221 + 1) + 48LL))(v221);
      if ( !v222 )
        goto LABEL_705;
      goto LABEL_703;
    }
LABEL_700:
    if ( !v222 )
      goto LABEL_705;
    goto LABEL_703;
  }
  ++*(_DWORD *)v222;
  if ( v221 )
  {
    v311 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v221, v222);
    v11 = (*v221)-- == 1;
    if ( v11 )
      goto LABEL_696;
    goto LABEL_700;
  }
  v311 = 0;
LABEL_703:
  v11 = (*(_DWORD *)v222)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v222 + 8) + 48LL))(v222);
LABEL_705:
  v223 = (_DWORD *)v6[4];
  if ( v223 )
    ++*v223;
  v224 = v320;
  if ( v320 )
    ++*v320;
  v225 = v6[4];
  if ( !v225 )
  {
    v226 = 0;
    if ( !v224 )
      goto LABEL_721;
    v11 = (*v224)-- == 1;
    if ( v11 )
    {
LABEL_712:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v224 + 1) + 48LL))(v224);
      if ( !v225 )
        goto LABEL_721;
      goto LABEL_719;
    }
LABEL_716:
    if ( !v225 )
      goto LABEL_721;
    goto LABEL_719;
  }
  ++*(_DWORD *)v225;
  if ( v224 )
  {
    v226 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v224, v225);
    v11 = (*v224)-- == 1;
    if ( v11 )
      goto LABEL_712;
    goto LABEL_716;
  }
  v226 = 0;
LABEL_719:
  v11 = (*(_DWORD *)v225)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v225 + 8) + 48LL))(v225);
LABEL_721:
  v227 = (_DWORD *)v6[23];
  if ( v227 )
    ++*v227;
  v228 = v320;
  if ( v320 )
    ++*v320;
  v229 = v6[8];
  if ( !v229 )
  {
    v230 = 0;
    if ( !v228 )
      goto LABEL_737;
    v11 = (*v228)-- == 1;
    if ( v11 )
    {
LABEL_728:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v228 + 1) + 48LL))(v228);
      if ( !v229 )
        goto LABEL_737;
      goto LABEL_735;
    }
LABEL_732:
    if ( !v229 )
      goto LABEL_737;
    goto LABEL_735;
  }
  ++*(_DWORD *)v229;
  if ( v228 )
  {
    v230 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v228, v229);
    v11 = (*v228)-- == 1;
    if ( v11 )
      goto LABEL_728;
    goto LABEL_732;
  }
  v230 = 0;
LABEL_735:
  v11 = (*(_DWORD *)v229)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v229 + 8) + 48LL))(v229);
LABEL_737:
  v231 = (_DWORD *)v6[12];
  if ( v231 )
    ++*v231;
  v232 = v326;
  if ( v326 )
    ++*v326;
  v233 = ((__int64 (__fastcall *)(__int64, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, _DWORD *))v301)(
           3,
           4,
           v220,
           v311,
           v223,
           v226,
           v227,
           v230,
           v231,
           v232);
  v20 = 1;
  v234 = v301(1, 1, v233);
  v22 = 0;
  v235 = v305(0, v314, 1, 0, v234, 0);
  if ( !v235 )
    goto LABEL_652;
  v11 = (*(_DWORD *)v235)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v235 + 8) + 48LL))(v235);
  v236 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v237 = v6[24];
  if ( v237 )
  {
    ++*(_DWORD *)v237;
    v238 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v316, v237, 1);
    v11 = (*(_DWORD *)v237)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v237 + 8) + 48LL))(v237);
  }
  else
  {
    v238 = 0;
  }
  v239 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v240 = v319;
  if ( v319 )
    ++*v319;
  v241 = *v6;
  if ( !*v6 )
  {
    v242 = 0;
    if ( !v240 )
      goto LABEL_762;
    v11 = (*v240)-- == 1;
    if ( v11 )
    {
LABEL_753:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v240 + 1) + 48LL))(v240);
      if ( !v241 )
        goto LABEL_762;
      goto LABEL_760;
    }
LABEL_757:
    if ( !v241 )
      goto LABEL_762;
    goto LABEL_760;
  }
  ++*(_DWORD *)v241;
  if ( v240 )
  {
    v242 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v240, v241);
    v11 = (*v240)-- == 1;
    if ( v11 )
      goto LABEL_753;
    goto LABEL_757;
  }
  v242 = 0;
LABEL_760:
  v11 = (*(_DWORD *)v241)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v241 + 8) + 48LL))(v241);
LABEL_762:
  v243 = (_DWORD *)v6[25];
  if ( v243 )
    ++*v243;
  v20 = 1;
  v244 = v239(1, 2, v242);
  v22 = 0;
  v245 = v236(0, v238, 1, 0, v244, 0);
  if ( !v245 )
    goto LABEL_652;
  v246 = v245;
  v247 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v245);
  v11 = (*(_DWORD *)v246)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v246 + 8) + 48LL))(v246);
  if ( v247 != -1 )
  {
    if ( !v247 )
      goto LABEL_875;
    v306 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v248 = v319;
    if ( v319 )
      ++*v319;
    v249 = *v6;
    if ( *v6 )
    {
      ++*(_DWORD *)v249;
      if ( !v248 )
      {
        v250 = 0;
LABEL_814:
        v11 = (*(_DWORD *)v249)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v249 + 8) + 48LL))(v249);
LABEL_816:
        v259 = v6[25];
        if ( v259 )
        {
          ++*(_DWORD *)v259;
          if ( !v250 )
          {
            v302 = 0;
LABEL_826:
            v11 = (*(_DWORD *)v259)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v259 + 8) + 48LL))(v259);
LABEL_828:
            v260 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64, __int64, _DWORD *))(qword_1800DEEA0 + 40);
            v261 = v320;
            if ( v320 )
              ++*v320;
            v262 = v6[3];
            if ( v262 )
            {
              ++*(_DWORD *)v262;
              if ( !v261 )
              {
                v263 = 0;
LABEL_840:
                v11 = (*(_DWORD *)v262)-- == 1;
                if ( v11 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v262 + 8) + 48LL))(v262);
LABEL_842:
                v264 = v320;
                if ( v320 )
                  ++*v320;
                v265 = v6[4];
                if ( v265 )
                {
                  ++*(_DWORD *)v265;
                  if ( !v264 )
                  {
                    v266 = 0;
LABEL_854:
                    v11 = (*(_DWORD *)v265)-- == 1;
                    if ( v11 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v265 + 8) + 48LL))(v265);
LABEL_856:
                    v267 = v320;
                    if ( v320 )
                      ++*v320;
                    v268 = v6[8];
                    if ( v268 )
                    {
                      ++*(_DWORD *)v268;
                      if ( !v267 )
                      {
                        v269 = 0;
                        goto LABEL_868;
                      }
                      v269 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v267, v268);
                      v11 = (*v267)-- == 1;
                      if ( v11 )
                        goto LABEL_861;
                    }
                    else
                    {
                      v269 = 0;
                      if ( !v267 )
                      {
LABEL_870:
                        v270 = v326;
                        if ( v326 )
                          ++*v326;
                        v20 = 1;
                        v271 = v260(1, 4, v263, v266, v269, v270);
                        v22 = 0;
                        v272 = v306(0, v302, 1, 0, v271, 0);
                        if ( !v272 )
                          goto LABEL_652;
                        v11 = (*(_DWORD *)v272)-- == 1;
                        if ( v11 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v272 + 8) + 48LL))(v272);
LABEL_875:
                        v303 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
                        v273 = v6[15];
                        if ( v273 )
                        {
                          ++*(_DWORD *)v273;
                          v274 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(
                                   v316,
                                   v273,
                                   1);
                          v11 = (*(_DWORD *)v273)-- == 1;
                          if ( v11 )
                          {
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v273 + 8) + 48LL))(v273);
                            v275 = v6[16];
                            if ( !v275 )
                              goto LABEL_878;
                            goto LABEL_884;
                          }
                        }
                        else
                        {
                          v274 = 0;
                        }
                        v275 = v6[16];
                        if ( !v275 )
                        {
LABEL_878:
                          v309 = 0;
                          if ( !v274 )
                            goto LABEL_891;
                          v11 = (*(_DWORD *)v274)-- == 1;
                          if ( !v11 )
                            goto LABEL_880;
                          goto LABEL_886;
                        }
LABEL_884:
                        ++*(_DWORD *)v275;
                        if ( !v274 )
                        {
                          v309 = 0;
LABEL_889:
                          v11 = (*(_DWORD *)v275)-- == 1;
                          if ( v11 )
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v275 + 8) + 48LL))(v275);
LABEL_891:
                          v315 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
                          v276 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
                          v312 = (__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64))v276;
                          v307 = (_DWORD *)v6[26];
                          if ( v307 )
                          {
                            ++*v307;
                            v276 = *(__int64 (__fastcall **)(_QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 88);
                          }
                          v277 = v320;
                          if ( v320 )
                            ++*v320;
                          v278 = v6[3];
                          if ( v278 )
                          {
                            ++*(_DWORD *)v278;
                            if ( !v277 )
                            {
                              v279 = 0;
LABEL_905:
                              v11 = (*(_DWORD *)v278)-- == 1;
                              if ( v11 )
                                (*(void (__fastcall **)(__int64))(*(_QWORD *)(v278 + 8) + 48LL))(v278);
LABEL_907:
                              v328 = v276(0, v279, 0xFFFFFFFFLL, 0);
                              v280 = (_DWORD *)v6[18];
                              if ( v280 )
                                ++*v280;
                              v281 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
                              v282 = v320;
                              if ( v320 )
                                ++*v320;
                              v283 = v6[4];
                              if ( v283 )
                              {
                                ++*(_DWORD *)v283;
                                if ( !v282 )
                                {
                                  v284 = 0;
LABEL_921:
                                  v11 = (*(_DWORD *)v283)-- == 1;
                                  if ( v11 )
                                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v283 + 8) + 48LL))(v283);
LABEL_923:
                                  v285 = v281(0, v284, 0xFFFFFFFFLL, 0);
                                  v286 = (_DWORD *)v6[27];
                                  if ( v286 )
                                    ++*v286;
                                  v287 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                  v288 = v320;
                                  if ( v320 )
                                    ++*v320;
                                  v289 = v6[8];
                                  if ( v289 )
                                  {
                                    ++*(_DWORD *)v289;
                                    if ( !v288 )
                                    {
                                      v290 = 0;
LABEL_937:
                                      v11 = (*(_DWORD *)v289)-- == 1;
                                      if ( v11 )
                                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v289 + 8) + 48LL))(v289);
LABEL_939:
                                      v291 = v287(0, v290, 0xFFFFFFFFLL, 0);
                                      v292 = (_DWORD *)v6[28];
                                      if ( v292 )
                                        ++*v292;
                                      v293 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
                                      v294 = v326;
                                      if ( v326 )
                                        ++*v326;
                                      v22 = 0;
                                      v295 = v293(0, v294, 0xFFFFFFFFLL, 0);
                                      v296 = v312(8, v307, v328, v280, v285, v286, v291, v292, v295);
                                      v20 = 1;
                                      v297 = v315(1, 1, v296);
                                      v298 = v303(0, v309, 1, 0, v297, 0);
                                      if ( v298 )
                                      {
                                        v11 = (*(_DWORD *)v298)-- == 1;
                                        if ( v11 )
                                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v298 + 8) + 48LL))(v298);
                                        v22 = (_DWORD *)v6[29];
                                        if ( !v22 )
                                          goto LABEL_651;
                                        goto LABEL_650;
                                      }
                                      goto LABEL_652;
                                    }
                                    v290 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                             v288,
                                             v289);
                                    v11 = (*v288)-- == 1;
                                    if ( v11 )
                                    {
LABEL_930:
                                      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v288 + 1) + 48LL))(v288);
                                      if ( !v289 )
                                        goto LABEL_939;
                                      goto LABEL_937;
                                    }
                                  }
                                  else
                                  {
                                    v290 = 0;
                                    if ( !v288 )
                                      goto LABEL_939;
                                    v11 = (*v288)-- == 1;
                                    if ( v11 )
                                      goto LABEL_930;
                                  }
                                  if ( !v289 )
                                    goto LABEL_939;
                                  goto LABEL_937;
                                }
                                v284 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(
                                         v282,
                                         v283);
                                v11 = (*v282)-- == 1;
                                if ( v11 )
                                {
LABEL_914:
                                  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v282 + 1) + 48LL))(v282);
                                  if ( !v283 )
                                    goto LABEL_923;
                                  goto LABEL_921;
                                }
                              }
                              else
                              {
                                v284 = 0;
                                if ( !v282 )
                                  goto LABEL_923;
                                v11 = (*v282)-- == 1;
                                if ( v11 )
                                  goto LABEL_914;
                              }
                              if ( !v283 )
                                goto LABEL_923;
                              goto LABEL_921;
                            }
                            v279 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v277, v278);
                            v11 = (*v277)-- == 1;
                            if ( v11 )
                            {
LABEL_898:
                              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v277 + 1) + 48LL))(v277);
                              if ( !v278 )
                                goto LABEL_907;
                              goto LABEL_905;
                            }
                          }
                          else
                          {
                            v279 = 0;
                            if ( !v277 )
                              goto LABEL_907;
                            v11 = (*v277)-- == 1;
                            if ( v11 )
                              goto LABEL_898;
                          }
                          if ( !v278 )
                            goto LABEL_907;
                          goto LABEL_905;
                        }
                        v309 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v274, v275);
                        v11 = (*(_DWORD *)v274)-- == 1;
                        if ( !v11 )
                        {
LABEL_880:
                          if ( !v275 )
                            goto LABEL_891;
                          goto LABEL_889;
                        }
LABEL_886:
                        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v274 + 8) + 48LL))(v274);
                        if ( !v275 )
                          goto LABEL_891;
                        goto LABEL_889;
                      }
                      v11 = (*v267)-- == 1;
                      if ( v11 )
                      {
LABEL_861:
                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v267 + 1) + 48LL))(v267);
                        if ( !v268 )
                          goto LABEL_870;
LABEL_868:
                        v11 = (*(_DWORD *)v268)-- == 1;
                        if ( v11 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v268 + 8) + 48LL))(v268);
                        goto LABEL_870;
                      }
                    }
                    if ( !v268 )
                      goto LABEL_870;
                    goto LABEL_868;
                  }
                  v266 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v264, v265);
                  v11 = (*v264)-- == 1;
                  if ( v11 )
                  {
LABEL_847:
                    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v264 + 1) + 48LL))(v264);
                    if ( !v265 )
                      goto LABEL_856;
                    goto LABEL_854;
                  }
                }
                else
                {
                  v266 = 0;
                  if ( !v264 )
                    goto LABEL_856;
                  v11 = (*v264)-- == 1;
                  if ( v11 )
                    goto LABEL_847;
                }
                if ( !v265 )
                  goto LABEL_856;
                goto LABEL_854;
              }
              v263 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v261, v262);
              v11 = (*v261)-- == 1;
              if ( v11 )
              {
LABEL_833:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v261 + 1) + 48LL))(v261);
                if ( !v262 )
                  goto LABEL_842;
                goto LABEL_840;
              }
            }
            else
            {
              v263 = 0;
              if ( !v261 )
                goto LABEL_842;
              v11 = (*v261)-- == 1;
              if ( v11 )
                goto LABEL_833;
            }
            if ( !v262 )
              goto LABEL_842;
            goto LABEL_840;
          }
          v302 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v250, v259);
          v11 = (*(_DWORD *)v250)-- == 1;
          if ( v11 )
          {
LABEL_819:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v250 + 8) + 48LL))(v250);
            if ( !v259 )
              goto LABEL_828;
            goto LABEL_826;
          }
        }
        else
        {
          v302 = 0;
          if ( !v250 )
            goto LABEL_828;
          v11 = (*(_DWORD *)v250)-- == 1;
          if ( v11 )
            goto LABEL_819;
        }
        if ( !v259 )
          goto LABEL_828;
        goto LABEL_826;
      }
      v250 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v248, v249);
      v11 = (*v248)-- == 1;
      if ( v11 )
      {
LABEL_774:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v248 + 1) + 48LL))(v248);
        if ( !v249 )
          goto LABEL_816;
        goto LABEL_814;
      }
    }
    else
    {
      v250 = 0;
      if ( !v248 )
        goto LABEL_816;
      v11 = (*v248)-- == 1;
      if ( v11 )
        goto LABEL_774;
    }
    if ( !v249 )
      goto LABEL_816;
    goto LABEL_814;
  }
LABEL_776:
  v22 = 0;
  v131 = v319;
  if ( !v319 )
    goto LABEL_777;
LABEL_653:
  v11 = (*v131)-- == 1;
  if ( !v11 )
    goto LABEL_777;
  (*(void (**)(void))(*((_QWORD *)v131 + 1) + 48LL))();
  v216 = v320;
  if ( !v320 )
    goto LABEL_780;
LABEL_778:
  v11 = (*v216)-- == 1;
  if ( v11 )
    (*(void (**)(void))(*((_QWORD *)v216 + 1) + 48LL))();
LABEL_780:
  v251 = v321;
  if ( v321 )
  {
    v11 = (*v321)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v251 + 1) + 48LL))();
  }
  v252 = v322;
  if ( v322 )
  {
    v11 = (*v322)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v252 + 1) + 48LL))();
  }
  v253 = v323;
  if ( v323 )
  {
    v11 = (*v323)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v253 + 1) + 48LL))();
  }
  v254 = v324;
  if ( v324 )
  {
    v11 = (*v324)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v254 + 1) + 48LL))();
  }
  v255 = v325;
  if ( v325 )
  {
    v11 = (*v325)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v255 + 1) + 48LL))();
  }
  v256 = v326;
  if ( v326 && (v11 = *v326 == 1, --*v326, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v256 + 1) + 48LL))();
    v257 = v327;
    if ( !v327 )
      goto LABEL_799;
  }
  else
  {
    v257 = v327;
    if ( !v327 )
      goto LABEL_799;
  }
  v11 = (*(_DWORD *)v257)-- == 1;
  if ( v11 )
  {
    (*(void (**)(void))(*(_QWORD *)(v257 + 8) + 48LL))();
    if ( v20 == 1 )
      goto LABEL_800;
    goto LABEL_806;
  }
LABEL_799:
  if ( v20 == 1 )
  {
LABEL_800:
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
LABEL_806:
  if ( v22 )
    return v22;
  v22 = *(_DWORD **)(qword_1800DEEA0 + 224);
  if ( v22 )
  {
    ++*v22;
    return v22;
  }
  return 0;
}


// 0x180093090 HexaSortGame__process_pending_cascade_animations

void *__fastcall HexaSortGame__process_pending_cascade_animations(void *frame, void *args)
{
  __int64 v4; // r12
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  _QWORD *v6; // rdi
  __int64 *v8; // r12
  _DWORD *v9; // rbx
  __int64 v10; // rsi
  unsigned __int64 v11; // r13
  int v12; // esi
  bool v13; // zf
  __int64 v14; // rdi
  _DWORD *v15; // rcx
  _DWORD *v16; // rcx
  int v17; // esi
  __int64 (__fastcall *v18)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v19; // rbx
  __int64 v20; // rdi
  __int64 v21; // rbx
  __int64 v22; // rbx
  __int64 v23; // rsi
  __int64 (__fastcall *v24)(__int64, __int64, __int64); // rdi
  __int64 (__fastcall *v25)(__int64); // rax
  _DWORD *v26; // rdx
  __int64 v27; // rax
  __int64 v28; // rax
  __int64 v29; // rax
  __int64 v30; // rax
  __int64 (__fastcall *v31)(__int64, __int64, __int64); // rbx
  __int64 (__fastcall *v32)(_QWORD, __int64, __int64, _QWORD); // rdi
  _DWORD *v33; // r14
  __int64 (__fastcall *v34)(_QWORD, __int64, __int64, _QWORD); // rbp
  __int64 (__fastcall *v35)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v36; // rsi
  __int64 (__fastcall *v37)(__int64, __int64, __int64); // r15
  _DWORD *v38; // rbx
  __int64 v39; // rsi
  __int64 (__fastcall *v40)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rdi
  __int64 v41; // rbp
  __int64 v42; // rax
  __int64 v43; // rax
  __int64 v44; // rax
  _DWORD *v45; // r9
  __int64 v46; // rax
  __int64 v47; // rax
  __int64 v48; // rax
  __int64 (__fastcall *v49)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v50; // rdi
  __int64 v51; // rax
  __int64 (__fastcall *v52)(__int64, __int64, _DWORD *, _DWORD *, __int64); // r15
  _DWORD *v53; // rdi
  _DWORD *v54; // rbx
  __int64 v55; // rsi
  __int64 v56; // rbp
  __int64 v57; // rax
  __int64 v58; // rax
  _DWORD *v59; // rcx
  __int64 (__fastcall *v60)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r14
  __int64 v61; // rdi
  __int64 v62; // rax
  __int64 (__fastcall *v63)(__int64, __int64, _DWORD *, _DWORD *, __int64); // r15
  _DWORD *v64; // rdi
  _DWORD *v65; // rbx
  __int64 v66; // rsi
  __int64 v67; // rbp
  __int64 v68; // rax
  __int64 v69; // rax
  _DWORD *v70; // rcx
  _DWORD *v71; // rax
  _DWORD *v72; // rcx
  _DWORD *v73; // rbx
  __int64 v74; // rsi
  __int64 v75; // rax
  _DWORD *v76; // rcx
  __int64 v77; // rax
  _DWORD *v78; // rsi
  _DWORD *v79; // rcx
  char v80; // al
  __int64 v81; // rdi
  __int64 v82; // rbx
  _DWORD *v83; // rcx
  _DWORD *v84; // rbx
  __int64 v85; // rsi
  __int64 v86; // rdi
  _DWORD *v87; // rcx
  _DWORD *v88; // rbx
  __int64 v89; // rsi
  __int64 v90; // rdi
  _DWORD *v91; // rcx
  _DWORD *v92; // rbx
  __int64 v93; // rsi
  __int64 v94; // rdi
  _DWORD *v95; // rcx
  __int64 v96; // rsi
  __int64 v97; // rdi
  __int64 v98; // rsi
  __int64 (__fastcall *v99)(_QWORD, _DWORD *, __int64, _QWORD); // r14
  _DWORD *v100; // rsi
  __int64 (__fastcall *v101)(_QWORD, _DWORD *, __int64, _QWORD); // rbp
  _DWORD *v102; // rdx
  _DWORD *v103; // rdi
  __int64 (__fastcall *v104)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v105; // rdx
  __int64 v106; // rbx
  _DWORD *v107; // r15
  __int64 (__fastcall *v108)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v109; // rdx
  __int64 v110; // rbp
  __int64 (__fastcall *v111)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v112; // rdx
  __int64 v113; // rax
  __int64 v114; // rax
  __int64 v115; // rax
  __int64 v116; // rax
  __int64 (__fastcall *v117)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v118; // rbx
  __int64 v119; // rdi
  __int64 v120; // rsi
  __int64 (__fastcall *v121)(__int64, __int64); // rax
  __int64 v122; // rax
  __int64 v123; // rax
  _DWORD *v124; // rcx
  __int64 (__fastcall *v125)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v126; // rbx
  __int64 v127; // rdi
  __int64 v128; // rsi
  __int64 (__fastcall *v129)(__int64, __int64); // rax
  __int64 v130; // rax
  __int64 v131; // rax
  _DWORD *v132; // rcx
  __int64 (__fastcall *v133)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v134; // rbx
  __int64 v135; // rdi
  __int64 v136; // rsi
  __int64 (__fastcall *v137)(__int64, __int64); // rax
  __int64 v138; // rax
  __int64 v139; // rax
  _DWORD *v140; // rcx
  __int64 (__fastcall *v141)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v142; // rbx
  __int64 v143; // rdi
  __int64 v144; // rsi
  __int64 (__fastcall *v145)(__int64, __int64); // rax
  __int64 v146; // rax
  __int64 v147; // rax
  _DWORD *v148; // rcx
  __int64 (__fastcall *v149)(__int64, __int64, __int64, __int64); // r14
  _DWORD *v150; // rbx
  __int64 v151; // rsi
  __int64 v152; // r15
  __int64 (__fastcall *v153)(__int64, __int64, __int64); // rdi
  _DWORD *v154; // rbp
  __int64 v155; // rbx
  __int64 v156; // rsi
  __int64 (__fastcall *v157)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v158; // rcx
  _DWORD *v159; // rdx
  __int64 v160; // rax
  __int64 v161; // rax
  __int64 v162; // rax
  _DWORD *v163; // rcx
  __int64 (__fastcall *v164)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbx
  __int64 v165; // rdi
  __int64 v166; // rsi
  __int64 (__fastcall *v167)(__int64, __int64); // rax
  __int64 v168; // rax
  __int64 v169; // rax
  __int64 v170; // rsi
  __int64 v171; // rax
  _DWORD *v172; // rax
  _DWORD *v173; // rcx
  __int64 (__fastcall *v174)(_DWORD *, _DWORD *, __int64); // rbp
  _DWORD *v175; // rdx
  __int64 v176; // rax
  _DWORD *v177; // rcx
  __int64 (__fastcall *v178)(__int64, __int64, __int64); // rbp
  __int64 (__fastcall *v179)(__int64, __int64, __int64, __int64); // r14
  _DWORD *v180; // rbx
  __int64 v181; // rdi
  __int64 v182; // rsi
  __int64 (__fastcall *v183)(_DWORD *, _DWORD *, __int64); // rdi
  _DWORD *v184; // rcx
  _DWORD *v185; // rdx
  __int64 v186; // rax
  _DWORD *v187; // rdx
  __int64 v188; // rax
  _DWORD *v189; // rdx
  __int64 v190; // rax
  __int64 v191; // r15
  __int64 (__fastcall *v192)(__int64, __int64, __int64); // rsi
  _DWORD *v193; // rbp
  __int64 v194; // rbx
  __int64 v195; // rdi
  __int64 (__fastcall *v196)(_DWORD *, _DWORD *, __int64); // rbx
  _DWORD *v197; // rcx
  _DWORD *v198; // rdx
  __int64 v199; // rax
  _DWORD *v200; // rdx
  __int64 v201; // rax
  __int64 v202; // rax
  __int64 v203; // rax
  _DWORD *v204; // rcx
  __int64 (__fastcall *v205)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v206; // rdi
  __int64 v207; // rsi
  __int64 (__fastcall *v208)(__int64, __int64, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *); // r15
  _DWORD *v209; // rsi
  _DWORD *v210; // rbx
  __int64 v211; // rdi
  __int64 v212; // r14
  __int64 (__fastcall *v213)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  _DWORD *v214; // rbp
  __int64 v215; // rdi
  _DWORD *v216; // rax
  _DWORD *v217; // rcx
  __int64 (__fastcall *v218)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  __int64 v219; // rax
  __int64 v220; // rax
  _DWORD *v221; // rcx
  __int64 (__fastcall *v222)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rbp
  _DWORD *v223; // rbx
  __int64 v224; // rdi
  __int64 v225; // rsi
  __int64 v226; // rbx
  __int64 v227; // rdi
  __int64 (__fastcall *v228)(__int64, __int64); // rax
  __int64 v229; // rax
  __int64 v230; // rax
  __int64 (__fastcall *v231)(_DWORD *, _DWORD *, __int64); // rax
  _DWORD *v232; // rcx
  _DWORD *v233; // rdx
  int v234; // r14d
  __int64 (__fastcall *v235)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v236; // rsi
  __int64 v237; // rdi
  __int64 v238; // rsi
  __int64 (__fastcall *v239)(__int64, __int64, __int64); // r15
  __int64 (__fastcall *v240)(_QWORD, _DWORD *, __int64, _QWORD); // rsi
  _DWORD *v241; // rcx
  __int64 (__fastcall *v242)(_QWORD, _DWORD *, __int64, _QWORD); // rbp
  _DWORD *v243; // rdx
  __int64 v244; // rbp
  _DWORD *v245; // rbx
  __int64 v246; // rdi
  __int64 (__fastcall *v247)(__int64, __int64, __int64); // r15
  _DWORD *v248; // rbx
  __int64 v249; // rdi
  __int64 v250; // rbp
  __int64 v251; // rax
  __int64 v252; // rax
  __int64 v253; // rax
  __int64 v254; // rax
  __int64 v255; // rax
  __int64 v256; // rax
  _DWORD *v257; // rbx
  __int64 v258; // rsi
  __int64 v259; // rax
  __int64 v260; // rdi
  int v261; // ebp
  _DWORD *v262; // rcx
  _DWORD *v263; // rcx
  _DWORD *v264; // rcx
  _DWORD *v265; // rcx
  _DWORD *v266; // rcx
  _DWORD *v267; // rcx
  _DWORD *v268; // rcx
  _DWORD *v269; // rcx
  _DWORD *v270; // rcx
  _DWORD *v271; // rcx
  _DWORD *v272; // rcx
  _DWORD *v273; // rcx
  _DWORD *v274; // rcx
  _DWORD *v275; // rcx
  _DWORD *v276; // rcx
  __int64 (__fastcall *v277)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+50h] [rbp-138h]
  __int64 v278; // [rsp+50h] [rbp-138h]
  __int64 v279; // [rsp+50h] [rbp-138h]
  __int64 (__fastcall *v280)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+50h] [rbp-138h]
  __int64 v281; // [rsp+50h] [rbp-138h]
  __int64 (__fastcall *v282)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+50h] [rbp-138h]
  __int64 (__fastcall *v283)(__int64, __int64, __int64); // [rsp+58h] [rbp-130h]
  __int64 v284; // [rsp+58h] [rbp-130h]
  _DWORD *v285; // [rsp+58h] [rbp-130h]
  __int64 (__fastcall *v286)(__int64, __int64, __int64); // [rsp+58h] [rbp-130h]
  __int64 v287; // [rsp+60h] [rbp-128h]
  __int64 v288; // [rsp+60h] [rbp-128h]
  __int64 (__fastcall *v289)(_QWORD, __int64, __int64, _QWORD); // [rsp+60h] [rbp-128h]
  __int64 (__fastcall *v290)(__int64, _DWORD *, __int64); // [rsp+68h] [rbp-120h]
  __int64 v291; // [rsp+68h] [rbp-120h]
  _DWORD *v292; // [rsp+68h] [rbp-120h]
  __int64 v293; // [rsp+70h] [rbp-118h]
  __int64 (__fastcall *v294)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+70h] [rbp-118h]
  __int64 (__fastcall *v295)(_QWORD, __int64, __int64, _QWORD); // [rsp+78h] [rbp-110h]
  __int64 (__fastcall *v296)(__int64, __int64, __int64); // [rsp+78h] [rbp-110h]
  __int64 v297; // [rsp+78h] [rbp-110h]
  char v298[8]; // [rsp+80h] [rbp-108h] BYREF
  __int64 v299; // [rsp+88h] [rbp-100h]
  __int64 v300; // [rsp+98h] [rbp-F0h]
  _DWORD *v301; // [rsp+A0h] [rbp-E8h] BYREF
  _DWORD *v302; // [rsp+A8h] [rbp-E0h]
  _DWORD *v303; // [rsp+B0h] [rbp-D8h]
  _DWORD *v304; // [rsp+B8h] [rbp-D0h]
  _DWORD *v305; // [rsp+C0h] [rbp-C8h]
  _DWORD *v306; // [rsp+C8h] [rbp-C0h]
  _DWORD *v307; // [rsp+D0h] [rbp-B8h]
  _DWORD *v308; // [rsp+D8h] [rbp-B0h]
  _DWORD *v309; // [rsp+E0h] [rbp-A8h]
  _DWORD *v310; // [rsp+E8h] [rbp-A0h]
  _DWORD *v311; // [rsp+F0h] [rbp-98h]
  _DWORD *v312; // [rsp+F8h] [rbp-90h]
  _DWORD *v313; // [rsp+100h] [rbp-88h]
  _DWORD *v314; // [rsp+108h] [rbp-80h]
  _DWORD *v315; // [rsp+110h] [rbp-78h]
  _DWORD *v316; // [rsp+118h] [rbp-70h]
  _DWORD *v317; // [rsp+120h] [rbp-68h]
  __int64 v318; // [rsp+130h] [rbp-58h]
  __int64 v319; // [rsp+138h] [rbp-50h]
  _DWORD *v320; // [rsp+140h] [rbp-48h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v298, 0, 168);
  v299 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v300 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v298, args, 1, &v301) )
    return 0;
  v8 = (__int64 *)(v4 + 24);
  v9 = v301;
  if ( v301 )
    ++*v301;
  v10 = *v8;
  if ( !*v8 )
  {
    v6 = 0;
    if ( !v9 )
    {
      LODWORD(v11) = 1;
      v15 = v301;
      if ( !v301 )
        goto LABEL_603;
      goto LABEL_29;
    }
    v13 = (*v9)-- == 1;
    if ( v13 )
      goto LABEL_11;
LABEL_15:
    if ( !v10 )
      goto LABEL_17;
LABEL_16:
    v13 = (*(_DWORD *)v10)-- == 1;
    if ( !v13 )
      goto LABEL_17;
    goto LABEL_20;
  }
  ++*(_DWORD *)v10;
  if ( !v9 )
  {
    v6 = 0;
    v13 = (*(_DWORD *)v10)-- == 1;
    if ( !v13 )
      goto LABEL_17;
LABEL_20:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
    LODWORD(v11) = 1;
    if ( !v6 )
      goto LABEL_536;
    goto LABEL_21;
  }
  v6 = (_QWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v9, v10);
  v13 = (*v9)-- == 1;
  if ( !v13 )
    goto LABEL_15;
LABEL_11:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v9 + 1) + 48LL))(v9);
  if ( v10 )
    goto LABEL_16;
LABEL_17:
  LODWORD(v11) = 1;
  if ( !v6 )
    goto LABEL_536;
LABEL_21:
  v12 = (*(__int64 (__fastcall **)(_QWORD *))(qword_1800DEEA0 + 408))(v6);
  v13 = (*(_DWORD *)v6)-- == 1;
  if ( v13 )
  {
    (*(void (__fastcall **)(_QWORD *))(v6[1] + 48LL))(v6);
    v13 = v12 == 0;
    if ( v12 < 0 )
      goto LABEL_536;
  }
  else
  {
    v13 = v12 == 0;
    if ( v12 < 0 )
      goto LABEL_536;
  }
  if ( v13 )
  {
    v14 = *(_QWORD *)(qword_1800DEEA0 + 232);
    if ( !v14 )
      goto LABEL_536;
  }
  else
  {
    v14 = *(_QWORD *)(qword_1800DEEA0 + 240);
    if ( !v14 )
      goto LABEL_536;
  }
  ++*(_DWORD *)v14;
  v17 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v14);
  v13 = (*(_DWORD *)v14)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v14 + 8) + 48LL))(v14);
  if ( v17 == -1 )
  {
LABEL_536:
    v6 = 0;
    v15 = v301;
    if ( !v301 )
      goto LABEL_603;
    goto LABEL_29;
  }
  v18 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v19 = v8[1];
  if ( v19 )
  {
    ++*(_DWORD *)v19;
    v20 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v19, 1);
    v13 = (*(_DWORD *)v19)-- == 1;
    if ( v13 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v19 + 8) + 48LL))(v19);
      if ( !v17 )
        goto LABEL_39;
LABEL_46:
      v22 = v8[2];
      if ( v22 )
      {
        ++*(_DWORD *)v22;
        if ( !v20 )
        {
          v23 = 0;
LABEL_56:
          v13 = (*(_DWORD *)v22)-- == 1;
          if ( v13 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
LABEL_58:
          v24 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
          v25 = *(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 88);
          v26 = (_DWORD *)v8[3];
          if ( v26 )
            ++*v26;
          LODWORD(v11) = 1;
          v27 = v25(1);
          v28 = v24(1, 1, v27);
          v6 = 0;
          v29 = v18(0, v23, 1, 0, v28, 0);
          if ( !v29 )
            goto LABEL_602;
          v13 = (*(_DWORD *)v29)-- == 1;
          if ( v13 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
          v6 = *(_QWORD **)(qword_1800DEEA0 + 224);
          if ( v6 )
            ++*(_DWORD *)v6;
          LODWORD(v11) = 2 - (v6 == 0);
          v15 = v301;
          if ( v301 )
            goto LABEL_29;
LABEL_603:
          v16 = v302;
          if ( !v302 )
            goto LABEL_606;
LABEL_604:
          v13 = (*v16)-- == 1;
          if ( v13 )
            (*(void (**)(void))(*((_QWORD *)v16 + 1) + 48LL))();
          goto LABEL_606;
        }
        v23 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v20, v22);
        v13 = (*(_DWORD *)v20)-- == 1;
        if ( v13 )
        {
LABEL_49:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
          if ( !v22 )
            goto LABEL_58;
          goto LABEL_56;
        }
      }
      else
      {
        v23 = 0;
        if ( !v20 )
          goto LABEL_58;
        v13 = (*(_DWORD *)v20)-- == 1;
        if ( v13 )
          goto LABEL_49;
      }
      if ( !v22 )
        goto LABEL_58;
      goto LABEL_56;
    }
  }
  else
  {
    v20 = 0;
  }
  if ( v17 )
    goto LABEL_46;
LABEL_39:
  v21 = v8[4];
  if ( !v21 )
  {
    v293 = 0;
    if ( !v20 )
      goto LABEL_74;
    v13 = (*(_DWORD *)v20)-- == 1;
    if ( v13 )
    {
LABEL_42:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
      if ( !v21 )
        goto LABEL_74;
      goto LABEL_72;
    }
LABEL_69:
    if ( !v21 )
      goto LABEL_74;
    goto LABEL_72;
  }
  ++*(_DWORD *)v21;
  if ( v20 )
  {
    v293 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v20, v21);
    v13 = (*(_DWORD *)v20)-- == 1;
    if ( v13 )
      goto LABEL_42;
    goto LABEL_69;
  }
  v293 = 0;
LABEL_72:
  v13 = (*(_DWORD *)v21)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
LABEL_74:
  v30 = qword_1800DEEA0;
  v31 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v32 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
  v33 = (_DWORD *)v8[5];
  v34 = v32;
  if ( v33 )
  {
    ++*v33;
    v30 = qword_1800DEEA0;
    v34 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
  }
  v35 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(v30 + 48);
  v36 = v8[6];
  v277 = v18;
  v283 = v31;
  v290 = (__int64 (__fastcall *)(__int64, _DWORD *, __int64))v32;
  v295 = v34;
  if ( v36 )
  {
    ++*(_DWORD *)v36;
    v287 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v36, 1);
    v13 = (*(_DWORD *)v36)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  }
  else
  {
    v287 = 0;
  }
  v37 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v38 = v301;
  if ( v301 )
    ++*v301;
  v39 = *v8;
  if ( !*v8 )
  {
    v40 = v35;
    v41 = 0;
    if ( !v38 )
      goto LABEL_94;
    v13 = (*v38)-- == 1;
    if ( v13 )
    {
LABEL_85:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v38 + 1) + 48LL))(v38);
      if ( !v39 )
        goto LABEL_94;
      goto LABEL_92;
    }
LABEL_89:
    if ( !v39 )
      goto LABEL_94;
    goto LABEL_92;
  }
  ++*(_DWORD *)v39;
  v40 = v35;
  if ( v38 )
  {
    v41 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v38, v39);
    v13 = (*v38)-- == 1;
    if ( v13 )
      goto LABEL_85;
    goto LABEL_89;
  }
  v41 = 0;
LABEL_92:
  v13 = (*(_DWORD *)v39)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
LABEL_94:
  LODWORD(v11) = 1;
  v42 = v37(1, 1, v41);
  v43 = v40(0, v287, 1, 0, v42, 0);
  v44 = v295(0, v43, 0xFFFFFFFFLL, 0);
  v45 = (_DWORD *)v8[7];
  if ( v45 )
    ++*v45;
  v46 = v290(3, v33, v44);
  v47 = v283(1, 1, v46);
  v6 = 0;
  v48 = v277(0, v293, 1, 0, v47, 0);
  if ( !v48 )
    goto LABEL_602;
  v13 = (*(_DWORD *)v48)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v48 + 8) + 48LL))(v48);
  v49 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v50 = v8[8];
  if ( v50 )
  {
    ++*(_DWORD *)v50;
    v51 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v50, 1);
    v13 = (*(_DWORD *)v50)-- == 1;
    v278 = v51;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v50 + 8) + 48LL))(v50);
  }
  else
  {
    v278 = 0;
  }
  v52 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 40);
  v53 = v301;
  if ( v301 )
    ++*v301;
  v54 = (_DWORD *)v8[9];
  if ( v54 )
    ++*v54;
  v55 = v8[10];
  if ( v55 )
  {
    ++*(_DWORD *)v55;
    v56 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v55, 1);
    v13 = (*(_DWORD *)v55)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
  }
  else
  {
    v56 = 0;
  }
  LODWORD(v11) = 1;
  v57 = v52(1, 3, v53, v54, v56);
  v6 = 0;
  v58 = v49(0, v278, 1, 0, v57, 0);
  if ( !v58 )
    goto LABEL_602;
  v59 = v302;
  v302 = (_DWORD *)v58;
  if ( v59 )
  {
    v13 = (*v59)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v59 + 1) + 48LL))();
  }
  v60 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v61 = v8[8];
  if ( v61 )
  {
    ++*(_DWORD *)v61;
    v62 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v61, 1);
    v13 = (*(_DWORD *)v61)-- == 1;
    v279 = v62;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v61 + 8) + 48LL))(v61);
  }
  else
  {
    v279 = 0;
  }
  v63 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 40);
  v64 = v301;
  if ( v301 )
    ++*v301;
  v65 = (_DWORD *)v8[11];
  if ( v65 )
    ++*v65;
  v66 = v8[12];
  if ( v66 )
  {
    ++*(_DWORD *)v66;
    v67 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v66, 1);
    v13 = (*(_DWORD *)v66)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
  }
  else
  {
    v67 = 0;
  }
  LODWORD(v11) = 1;
  v68 = v63(1, 3, v64, v65, v67);
  v6 = 0;
  v69 = v60(0, v279, 1, 0, v68, 0);
  if ( !v69 )
    goto LABEL_602;
  v70 = v303;
  v303 = (_DWORD *)v69;
  if ( v70 )
  {
    v13 = (*v70)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v70 + 1) + 48LL))();
  }
  v71 = (_DWORD *)v8[13];
  if ( !v71 )
    goto LABEL_536;
  ++*v71;
  v72 = v304;
  v304 = v71;
  if ( v72 )
  {
    v13 = (*v72)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v72 + 1) + 48LL))();
  }
  v73 = v301;
  if ( v301 )
    ++*v301;
  v74 = *v8;
  if ( !*v8 )
  {
    v6 = 0;
    if ( !v73 )
      goto LABEL_602;
    v13 = (*v73)-- == 1;
    if ( v13 )
    {
LABEL_140:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v73 + 1) + 48LL))(v73);
      if ( !v74 )
        goto LABEL_149;
      goto LABEL_147;
    }
    goto LABEL_144;
  }
  ++*(_DWORD *)v74;
  if ( v73 )
  {
    v6 = (_QWORD *)(*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v73, v74);
    v13 = (*v73)-- == 1;
    if ( v13 )
      goto LABEL_140;
LABEL_144:
    if ( !v74 )
      goto LABEL_149;
    goto LABEL_147;
  }
  v6 = 0;
LABEL_147:
  v13 = (*(_DWORD *)v74)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v74 + 8) + 48LL))(v74);
LABEL_149:
  if ( !v6 )
    goto LABEL_536;
  v75 = (*(__int64 (__fastcall **)(_QWORD *))(qword_1800DEEA0 + 400))(v6);
  if ( !v75 )
    goto LABEL_536;
  v291 = v75;
  v13 = (*(_DWORD *)v6)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(_QWORD *))(v6[1] + 48LL))(v6);
LABEL_156:
  while ( 2 )
  {
    v77 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v291);
    if ( !v77 )
    {
      v11 = (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() != 0;
      break;
    }
    v78 = (_DWORD *)v77;
    v79 = v305;
    v305 = (_DWORD *)v77;
    if ( !v79 )
      goto LABEL_161;
    v13 = (*v79)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v79 + 1) + 48LL))();
    v78 = v305;
    if ( !v305 )
    {
      v80 = 1;
      v78 = 0;
      v81 = v8[14];
      if ( !v81 )
      {
LABEL_167:
        v82 = 0;
        if ( !v80 )
        {
          v13 = (*v78)-- == 1;
          if ( v13 )
            goto LABEL_169;
        }
        goto LABEL_170;
      }
    }
    else
    {
LABEL_161:
      ++*v78;
      v80 = 0;
      v81 = v8[14];
      if ( !v81 )
        goto LABEL_167;
    }
    ++*(_DWORD *)v81;
    if ( !v78 )
      goto LABEL_167;
    v82 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v78, v81);
    v13 = (*v78)-- == 1;
    if ( v13 )
LABEL_169:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v78 + 1) + 48LL))(v78);
LABEL_170:
    if ( v81 )
    {
      v13 = (*(_DWORD *)v81)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v81 + 8) + 48LL))(v81);
    }
    LODWORD(v11) = 1;
    if ( !v82 )
      break;
    v83 = v306;
    v306 = (_DWORD *)v82;
    if ( v83 )
    {
      v13 = (*v83)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v83 + 1) + 48LL))();
    }
    v84 = v305;
    if ( v305 )
      ++*v305;
    v85 = v8[15];
    if ( !v85 )
    {
      if ( !v84 )
        break;
      v86 = 0;
      v13 = (*v84)-- == 1;
      if ( !v13 )
      {
LABEL_183:
        if ( !v85 )
          goto LABEL_191;
        goto LABEL_189;
      }
LABEL_182:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v84 + 1) + 48LL))(v84);
      goto LABEL_183;
    }
    ++*(_DWORD *)v85;
    if ( v84 )
    {
      v86 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v84, v85);
      v13 = (*v84)-- == 1;
      if ( !v13 )
        goto LABEL_183;
      goto LABEL_182;
    }
    v86 = 0;
LABEL_189:
    v13 = (*(_DWORD *)v85)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v85 + 8) + 48LL))(v85);
LABEL_191:
    if ( !v86 )
      break;
    v87 = v307;
    v307 = (_DWORD *)v86;
    if ( v87 )
    {
      v13 = (*v87)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v87 + 1) + 48LL))();
    }
    v88 = v305;
    if ( v305 )
      ++*v305;
    v89 = v8[16];
    if ( !v89 )
    {
      if ( !v88 )
        break;
      v90 = 0;
      v13 = (*v88)-- == 1;
      if ( !v13 )
      {
LABEL_201:
        if ( !v89 )
          goto LABEL_209;
        goto LABEL_207;
      }
LABEL_200:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v88 + 1) + 48LL))(v88);
      goto LABEL_201;
    }
    ++*(_DWORD *)v89;
    if ( v88 )
    {
      v90 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v88, v89);
      v13 = (*v88)-- == 1;
      if ( !v13 )
        goto LABEL_201;
      goto LABEL_200;
    }
    v90 = 0;
LABEL_207:
    v13 = (*(_DWORD *)v89)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v89 + 8) + 48LL))(v89);
LABEL_209:
    if ( !v90 )
      break;
    v91 = v308;
    v308 = (_DWORD *)v90;
    if ( v91 )
    {
      v13 = (*v91)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v91 + 1) + 48LL))();
    }
    v92 = v305;
    if ( v305 )
      ++*v305;
    v93 = v8[17];
    if ( !v93 )
    {
      if ( !v92 )
        break;
      v94 = 0;
      v13 = (*v92)-- == 1;
      if ( !v13 )
      {
LABEL_219:
        if ( !v93 )
          goto LABEL_227;
        goto LABEL_225;
      }
LABEL_218:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v92 + 1) + 48LL))(v92);
      goto LABEL_219;
    }
    ++*(_DWORD *)v93;
    if ( v92 )
    {
      v94 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v92, v93);
      v13 = (*v92)-- == 1;
      if ( !v13 )
        goto LABEL_219;
      goto LABEL_218;
    }
    v94 = 0;
LABEL_225:
    v13 = (*(_DWORD *)v93)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v93 + 8) + 48LL))(v93);
LABEL_227:
    if ( !v94 )
      break;
    v95 = v309;
    v309 = (_DWORD *)v94;
    if ( v95 )
    {
      v13 = (*v95)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v95 + 1) + 48LL))();
    }
    v280 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v96 = v8[1];
    if ( v96 )
    {
      ++*(_DWORD *)v96;
      v97 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v96, 1);
      v13 = (*(_DWORD *)v96)-- == 1;
      if ( v13 )
      {
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v96 + 8) + 48LL))(v96);
        v98 = v8[4];
        if ( !v98 )
          goto LABEL_234;
        goto LABEL_240;
      }
    }
    else
    {
      v97 = 0;
    }
    v98 = v8[4];
    if ( !v98 )
    {
LABEL_234:
      v284 = 0;
      if ( !v97 )
        goto LABEL_247;
      v13 = (*(_DWORD *)v97)-- == 1;
      if ( !v13 )
      {
LABEL_236:
        if ( !v98 )
          goto LABEL_247;
        goto LABEL_245;
      }
LABEL_242:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
      if ( !v98 )
        goto LABEL_247;
      goto LABEL_245;
    }
LABEL_240:
    ++*(_DWORD *)v98;
    if ( v97 )
    {
      v284 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v97, v98);
      v13 = (*(_DWORD *)v97)-- == 1;
      if ( !v13 )
        goto LABEL_236;
      goto LABEL_242;
    }
    v284 = 0;
LABEL_245:
    v13 = (*(_DWORD *)v98)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v98 + 8) + 48LL))(v98);
LABEL_247:
    v296 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
    v99 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
    v100 = (_DWORD *)v8[18];
    v101 = v99;
    if ( v100 )
    {
      ++*v100;
      v101 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
    }
    v102 = v306;
    if ( v306 )
      ++*v306;
    v288 = v101(0, v102, 0xFFFFFFFFLL, 0);
    v103 = (_DWORD *)v8[19];
    if ( v103 )
      ++*v103;
    v104 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
    v105 = v307;
    if ( v307 )
      ++*v307;
    v106 = v104(0, v105, 0xFFFFFFFFLL, 0);
    v107 = (_DWORD *)v8[20];
    if ( v107 )
      ++*v107;
    v108 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
    v109 = v308;
    if ( v308 )
      ++*v308;
    v110 = v108(0, v109, 0xFFFFFFFFLL, 0);
    v11 = v8[21];
    if ( v11 )
      ++*(_DWORD *)v11;
    v111 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
    v112 = v309;
    if ( v309 )
      ++*v309;
    v113 = v111(0, v112, 0xFFFFFFFFLL, 0);
    v114 = ((__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64, _DWORD *, __int64, unsigned __int64, __int64))v99)(
             8,
             v100,
             v288,
             v103,
             v106,
             v107,
             v110,
             v11,
             v113);
    LODWORD(v11) = 1;
    v115 = v296(1, 1, v114);
    v116 = v280(0, v284, 1, 0, v115, 0);
    if ( !v116 )
      break;
    v13 = (*(_DWORD *)v116)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v116 + 8) + 48LL))(v116);
    v117 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v118 = v301;
    if ( v301 )
      ++*v301;
    v119 = v8[22];
    if ( !v119 )
    {
      v120 = 0;
      if ( !v118 )
        goto LABEL_280;
      v13 = (*v118)-- == 1;
      if ( v13 )
      {
LABEL_271:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v118 + 1) + 48LL))(v118);
        if ( !v119 )
          goto LABEL_280;
        goto LABEL_278;
      }
LABEL_275:
      if ( !v119 )
        goto LABEL_280;
      goto LABEL_278;
    }
    ++*(_DWORD *)v119;
    if ( v118 )
    {
      v120 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v118, v119);
      v13 = (*v118)-- == 1;
      if ( v13 )
        goto LABEL_271;
      goto LABEL_275;
    }
    v120 = 0;
LABEL_278:
    v13 = (*(_DWORD *)v119)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v119 + 8) + 48LL))(v119);
LABEL_280:
    v121 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v306 )
      ++*v306;
    LODWORD(v11) = 1;
    v122 = v121(1, 1);
    v123 = v117(0, v120, 1, 0, v122, 0);
    if ( !v123 )
      break;
    v124 = v310;
    v310 = (_DWORD *)v123;
    if ( v124 )
    {
      v13 = (*v124)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v124 + 1) + 48LL))();
    }
    v125 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v126 = v301;
    if ( v301 )
      ++*v301;
    v127 = v8[22];
    if ( !v127 )
    {
      v128 = 0;
      if ( !v126 )
        goto LABEL_300;
      v13 = (*v126)-- == 1;
      if ( v13 )
      {
LABEL_291:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v126 + 1) + 48LL))(v126);
        if ( !v127 )
          goto LABEL_300;
        goto LABEL_298;
      }
LABEL_295:
      if ( !v127 )
        goto LABEL_300;
      goto LABEL_298;
    }
    ++*(_DWORD *)v127;
    if ( v126 )
    {
      v128 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v126, v127);
      v13 = (*v126)-- == 1;
      if ( v13 )
        goto LABEL_291;
      goto LABEL_295;
    }
    v128 = 0;
LABEL_298:
    v13 = (*(_DWORD *)v127)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v127 + 8) + 48LL))(v127);
LABEL_300:
    v129 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v307 )
      ++*v307;
    LODWORD(v11) = 1;
    v130 = v129(1, 1);
    v131 = v125(0, v128, 1, 0, v130, 0);
    if ( !v131 )
      break;
    v132 = v311;
    v311 = (_DWORD *)v131;
    if ( v132 )
    {
      v13 = (*v132)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v132 + 1) + 48LL))();
    }
    v133 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v134 = v301;
    if ( v301 )
      ++*v301;
    v135 = v8[23];
    if ( !v135 )
    {
      v136 = 0;
      if ( !v134 )
        goto LABEL_320;
      v13 = (*v134)-- == 1;
      if ( v13 )
      {
LABEL_311:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v134 + 1) + 48LL))(v134);
        if ( !v135 )
          goto LABEL_320;
        goto LABEL_318;
      }
LABEL_315:
      if ( !v135 )
        goto LABEL_320;
      goto LABEL_318;
    }
    ++*(_DWORD *)v135;
    if ( v134 )
    {
      v136 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v134, v135);
      v13 = (*v134)-- == 1;
      if ( v13 )
        goto LABEL_311;
      goto LABEL_315;
    }
    v136 = 0;
LABEL_318:
    v13 = (*(_DWORD *)v135)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v135 + 8) + 48LL))(v135);
LABEL_320:
    v137 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v306 )
      ++*v306;
    LODWORD(v11) = 1;
    v138 = v137(1, 1);
    v139 = v133(0, v136, 1, 0, v138, 0);
    if ( !v139 )
      break;
    v140 = v312;
    v312 = (_DWORD *)v139;
    if ( v140 )
    {
      v13 = (*v140)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v140 + 1) + 48LL))();
    }
    v141 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v142 = v301;
    if ( v301 )
      ++*v301;
    v143 = v8[23];
    if ( !v143 )
    {
      v144 = 0;
      if ( !v142 )
        goto LABEL_340;
      v13 = (*v142)-- == 1;
      if ( v13 )
      {
LABEL_331:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v142 + 1) + 48LL))(v142);
        if ( !v143 )
          goto LABEL_340;
        goto LABEL_338;
      }
LABEL_335:
      if ( !v143 )
        goto LABEL_340;
      goto LABEL_338;
    }
    ++*(_DWORD *)v143;
    if ( v142 )
    {
      v144 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v142, v143);
      v13 = (*v142)-- == 1;
      if ( v13 )
        goto LABEL_331;
      goto LABEL_335;
    }
    v144 = 0;
LABEL_338:
    v13 = (*(_DWORD *)v143)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v143 + 8) + 48LL))(v143);
LABEL_340:
    v145 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v307 )
      ++*v307;
    LODWORD(v11) = 1;
    v146 = v145(1, 1);
    v147 = v141(0, v144, 1, 0, v146, 0);
    if ( !v147 )
      break;
    v148 = v313;
    v313 = (_DWORD *)v147;
    if ( v148 )
    {
      v13 = (*v148)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v148 + 1) + 48LL))();
    }
    v149 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_1800DEEA0 + 40);
    v150 = v310;
    if ( v310 )
      ++*v310;
    v151 = v8[13];
    if ( !v151 )
    {
      v152 = 0;
      if ( !v150 )
        goto LABEL_360;
      v13 = (*v150)-- == 1;
      if ( v13 )
      {
LABEL_351:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v150 + 1) + 48LL))(v150);
        if ( !v151 )
          goto LABEL_360;
        goto LABEL_358;
      }
LABEL_355:
      if ( !v151 )
        goto LABEL_360;
      goto LABEL_358;
    }
    ++*(_DWORD *)v151;
    if ( v150 )
    {
      v152 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v150, v151);
      v13 = (*v150)-- == 1;
      if ( v13 )
        goto LABEL_351;
      goto LABEL_355;
    }
    v152 = 0;
LABEL_358:
    v13 = (*(_DWORD *)v151)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v151 + 8) + 48LL))(v151);
LABEL_360:
    v153 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 32);
    v154 = v310;
    if ( v310 )
      ++*v310;
    v155 = v8[24];
    if ( v155 )
    {
      ++*(_DWORD *)v155;
      if ( !v154 )
      {
        v156 = 0;
        goto LABEL_372;
      }
      v156 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v154, v155);
      v13 = (*v154)-- == 1;
      if ( v13 )
        goto LABEL_365;
      goto LABEL_369;
    }
    v156 = 0;
    if ( v154 )
    {
      v13 = (*v154)-- == 1;
      if ( v13 )
      {
LABEL_365:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v154 + 1) + 48LL))(v154);
        if ( !v155 )
          goto LABEL_374;
LABEL_372:
        v13 = (*(_DWORD *)v155)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v155 + 8) + 48LL))(v155);
        goto LABEL_374;
      }
LABEL_369:
      if ( !v155 )
        goto LABEL_374;
      goto LABEL_372;
    }
LABEL_374:
    v157 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
    v158 = v312;
    if ( v312 )
      ++*v312;
    v159 = v302;
    if ( v302 )
      ++*v302;
    v160 = v157(v158, v159, 29);
    v161 = v153(v156, v160, 36);
    LODWORD(v11) = 1;
    v162 = v149(1, 2, v152, v161);
    if ( !v162 )
      break;
    v163 = v310;
    v310 = (_DWORD *)v162;
    if ( v163 )
    {
      v13 = (*v163)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v163 + 1) + 48LL))();
    }
    v164 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v165 = v8[25];
    if ( v165 )
    {
      ++*(_DWORD *)v165;
      v166 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v165, 1);
      v13 = (*(_DWORD *)v165)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v165 + 8) + 48LL))(v165);
    }
    else
    {
      v166 = 0;
    }
    v167 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v309 )
      ++*v309;
    LODWORD(v11) = 1;
    v168 = v167(1, 1);
    v169 = v164(0, v166, 1, 0, v168, 0);
    if ( !v169 )
      break;
    v170 = v169;
    v171 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 400))(v169);
    if ( !v171 )
      break;
    v285 = (_DWORD *)v171;
    v13 = (*(_DWORD *)v170)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v170 + 8) + 48LL))(v170);
    while ( 1 )
    {
      v172 = (_DWORD *)(*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 112))(v285);
      if ( !v172 )
        break;
      v173 = v314;
      v314 = v172;
      if ( !v173 )
      {
        v174 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
LABEL_401:
        ++*v172;
        v175 = (_DWORD *)v8[26];
        if ( !v175 )
          goto LABEL_403;
LABEL_402:
        ++*v175;
        goto LABEL_403;
      }
      v13 = (*v173)-- == 1;
      if ( v13 )
        (*(void (**)(void))(*((_QWORD *)v173 + 1) + 48LL))();
      v172 = v314;
      v174 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
      if ( v314 )
        goto LABEL_401;
      v172 = 0;
      v175 = (_DWORD *)v8[26];
      if ( v175 )
        goto LABEL_402;
LABEL_403:
      v176 = v174(v172, v175, 29);
      if ( !v176 )
      {
        LODWORD(v11) = 1;
        v76 = v285;
        v13 = (*v285)-- == 1;
        if ( v13 )
          goto LABEL_530;
LABEL_155:
        if ( (_DWORD)v11 )
          goto LABEL_533;
        goto LABEL_156;
      }
      v177 = v315;
      v315 = (_DWORD *)v176;
      if ( v177 )
      {
        v13 = (*v177)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v177 + 1) + 48LL))();
      }
      v178 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 32);
      v179 = *(__int64 (__fastcall **)(__int64, __int64, __int64, __int64))(qword_1800DEEA0 + 40);
      v180 = v311;
      if ( v311 )
        ++*v311;
      v181 = v8[13];
      if ( !v181 )
      {
        v182 = 0;
        if ( !v180 )
          goto LABEL_421;
        v13 = (*v180)-- == 1;
        if ( !v13 )
        {
LABEL_416:
          if ( !v181 )
            goto LABEL_421;
          goto LABEL_419;
        }
        goto LABEL_412;
      }
      ++*(_DWORD *)v181;
      if ( v180 )
      {
        v182 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v180, v181);
        v13 = (*v180)-- == 1;
        if ( !v13 )
          goto LABEL_416;
LABEL_412:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v180 + 1) + 48LL))(v180);
        if ( !v181 )
          goto LABEL_421;
        goto LABEL_419;
      }
      v182 = 0;
LABEL_419:
      v13 = (*(_DWORD *)v181)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v181 + 8) + 48LL))(v181);
LABEL_421:
      v183 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
      v184 = v314;
      if ( v314 )
        ++*v314;
      v185 = (_DWORD *)v8[26];
      if ( v185 )
        ++*v185;
      v186 = v183(v184, v185, 34);
      v187 = (_DWORD *)v8[24];
      if ( v187 )
        ++*v187;
      v188 = v183((_DWORD *)v186, v187, 36);
      v189 = (_DWORD *)v8[27];
      if ( v189 )
        ++*v189;
      v190 = v183((_DWORD *)v188, v189, 29);
      v191 = v178(v182, v190, 7);
      v192 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 32);
      v193 = v311;
      if ( v311 )
        ++*v311;
      v194 = v8[24];
      if ( !v194 )
      {
        v195 = 0;
        if ( !v193 )
          goto LABEL_443;
        v13 = (*v193)-- == 1;
        if ( !v13 )
        {
LABEL_438:
          if ( !v194 )
            goto LABEL_443;
          goto LABEL_441;
        }
        goto LABEL_434;
      }
      ++*(_DWORD *)v194;
      if ( v193 )
      {
        v195 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v193, v194);
        v13 = (*v193)-- == 1;
        if ( !v13 )
          goto LABEL_438;
LABEL_434:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v193 + 1) + 48LL))(v193);
        if ( !v194 )
          goto LABEL_443;
        goto LABEL_441;
      }
      v195 = 0;
LABEL_441:
      v13 = (*(_DWORD *)v194)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v194 + 8) + 48LL))(v194);
LABEL_443:
      v196 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
      v197 = v313;
      if ( v313 )
        ++*v313;
      v198 = v314;
      if ( v314 )
        ++*v314;
      v199 = v196(v197, v198, 7);
      v200 = v302;
      if ( v302 )
        ++*v302;
      v201 = v196((_DWORD *)v199, v200, 29);
      v202 = v192(v195, v201, 36);
      LODWORD(v11) = 1;
      v203 = v179(1, 2, v191, v202);
      if ( !v203 )
        goto LABEL_154;
      v204 = v316;
      v316 = (_DWORD *)v203;
      if ( v204 )
      {
        v13 = (*v204)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v204 + 1) + 48LL))();
      }
      v205 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v206 = v301;
      if ( v301 )
        ++*v301;
      v207 = v8[28];
      if ( !v207 )
      {
        v281 = 0;
        if ( !v206 )
          goto LABEL_467;
        v13 = (*v206)-- == 1;
        if ( !v13 )
        {
LABEL_462:
          if ( !v207 )
            goto LABEL_467;
          goto LABEL_465;
        }
        goto LABEL_458;
      }
      ++*(_DWORD *)v207;
      if ( v206 )
      {
        v281 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v206, v207);
        v13 = (*v206)-- == 1;
        if ( !v13 )
          goto LABEL_462;
LABEL_458:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v206 + 1) + 48LL))(v206);
        if ( !v207 )
          goto LABEL_467;
        goto LABEL_465;
      }
      v281 = 0;
LABEL_465:
      v13 = (*(_DWORD *)v207)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v207 + 8) + 48LL))(v207);
LABEL_467:
      v208 = *(__int64 (__fastcall **)(__int64, __int64, _DWORD *, _DWORD *, __int64, _DWORD *, _DWORD *))(qword_1800DEEA0 + 40);
      v209 = v310;
      if ( v310 )
        ++*v310;
      v210 = v316;
      if ( v316 )
        ++*v316;
      v211 = v8[29];
      if ( v211 )
      {
        ++*(_DWORD *)v211;
        v212 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v211, 1);
        v13 = (*(_DWORD *)v211)-- == 1;
        if ( v13 )
        {
          v213 = v205;
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v211 + 8) + 48LL))(v211);
          v214 = v308;
          if ( !v308 )
          {
LABEL_479:
            v215 = 0;
            if ( !v212 )
              goto LABEL_488;
            v13 = (*(_DWORD *)v212)-- == 1;
            if ( !v13 )
            {
LABEL_481:
              if ( !v214 )
                goto LABEL_488;
              goto LABEL_486;
            }
            goto LABEL_476;
          }
        }
        else
        {
          v213 = v205;
          v214 = v308;
          if ( !v308 )
            goto LABEL_479;
        }
      }
      else
      {
        v213 = v205;
        v212 = 0;
        v214 = v308;
        if ( !v308 )
          goto LABEL_479;
      }
      ++*v214;
      if ( v212 )
      {
        v215 = (*(__int64 (__fastcall **)(__int64, _DWORD *))(qword_1800DEEA0 + 392))(v212, v214);
        v13 = (*(_DWORD *)v212)-- == 1;
        if ( !v13 )
          goto LABEL_481;
LABEL_476:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v212 + 8) + 48LL))(v212);
        if ( !v214 )
          goto LABEL_488;
        goto LABEL_486;
      }
      v215 = 0;
LABEL_486:
      v13 = (*v214)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v214 + 1) + 48LL))(v214);
LABEL_488:
      v216 = v315;
      if ( v315 )
        ++*v315;
      v217 = v303;
      v218 = v213;
      if ( v303 )
        ++*v303;
      LODWORD(v11) = 1;
      v219 = v208(1, 5, v209, v210, v215, v216, v217);
      v220 = v218(0, v281, 1, 0, v219, 0);
      if ( !v220 )
        goto LABEL_154;
      v221 = v317;
      v317 = (_DWORD *)v220;
      if ( v221 )
      {
        v13 = (*v221)-- == 1;
        if ( v13 )
          (*(void (**)(void))(*((_QWORD *)v221 + 1) + 48LL))();
      }
      v222 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v223 = v301;
      if ( v301 )
        ++*v301;
      v224 = v8[30];
      if ( !v224 )
      {
        v225 = 0;
        if ( !v223 )
          goto LABEL_510;
        v13 = (*v223)-- == 1;
        if ( !v13 )
        {
LABEL_505:
          if ( !v224 )
            goto LABEL_510;
          goto LABEL_508;
        }
        goto LABEL_501;
      }
      ++*(_DWORD *)v224;
      if ( v223 )
      {
        v225 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v223, v224);
        v13 = (*v223)-- == 1;
        if ( !v13 )
          goto LABEL_505;
LABEL_501:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v223 + 1) + 48LL))(v223);
        if ( !v224 )
          goto LABEL_510;
        goto LABEL_508;
      }
      v225 = 0;
LABEL_508:
      v13 = (*(_DWORD *)v224)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v224 + 8) + 48LL))(v224);
LABEL_510:
      v226 = v8[31];
      if ( v226 )
      {
        ++*(_DWORD *)v226;
        if ( !v225 )
        {
          v227 = 0;
LABEL_520:
          v13 = (*(_DWORD *)v226)-- == 1;
          if ( v13 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v226 + 8) + 48LL))(v226);
          goto LABEL_522;
        }
        v227 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v225, v226);
        v13 = (*(_DWORD *)v225)-- == 1;
        if ( v13 )
          goto LABEL_513;
      }
      else
      {
        v227 = 0;
        if ( !v225 )
          goto LABEL_522;
        v13 = (*(_DWORD *)v225)-- == 1;
        if ( v13 )
        {
LABEL_513:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v225 + 8) + 48LL))(v225);
          if ( v226 )
            goto LABEL_520;
          goto LABEL_522;
        }
      }
      if ( v226 )
        goto LABEL_520;
LABEL_522:
      v228 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
      if ( v317 )
        ++*v317;
      LODWORD(v11) = 1;
      v229 = v228(1, 1);
      v230 = v222(0, v227, 1, 0, v229, 0);
      if ( v230 )
      {
        v13 = (*(_DWORD *)v230)-- == 1;
        if ( v13 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v230 + 8) + 48LL))(v230);
        v231 = *(__int64 (__fastcall **)(_DWORD *, _DWORD *, __int64))(qword_1800DEEA0 + 32);
        v232 = v304;
        v233 = (_DWORD *)v8[24];
        if ( v233 )
          ++*v233;
        v304 = (_DWORD *)v231(v232, v233, 14);
        if ( v304 )
          continue;
      }
      goto LABEL_154;
    }
    v11 = (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() != 0;
LABEL_154:
    v76 = v285;
    v13 = (*v285)-- == 1;
    if ( !v13 )
      goto LABEL_155;
LABEL_530:
    (*(void (**)(void))(*((_QWORD *)v76 + 1) + 48LL))();
    if ( !(_DWORD)v11 )
      continue;
    break;
  }
LABEL_533:
  v13 = (*(_DWORD *)v291)-- == 1;
  if ( v13 )
    (*(void (**)(void))(*(_QWORD *)(v291 + 8) + 48LL))();
  v234 = 1;
  if ( (_DWORD)v11 )
    goto LABEL_536;
  v235 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v236 = v8[1];
  if ( !v236 )
  {
    v237 = 0;
    goto LABEL_546;
  }
  ++*(_DWORD *)v236;
  v237 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v236, 1);
  v13 = (*(_DWORD *)v236)-- == 1;
  if ( !v13 )
  {
LABEL_546:
    v238 = v8[4];
    if ( v238 )
      goto LABEL_547;
LABEL_541:
    v318 = 0;
    if ( !v237 )
      goto LABEL_554;
    v13 = (*(_DWORD *)v237)-- == 1;
    if ( v13 )
      goto LABEL_549;
LABEL_543:
    if ( !v238 )
      goto LABEL_554;
    goto LABEL_552;
  }
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v236 + 8) + 48LL))(v236);
  v238 = v8[4];
  if ( !v238 )
    goto LABEL_541;
LABEL_547:
  ++*(_DWORD *)v238;
  if ( !v237 )
  {
    v318 = 0;
    goto LABEL_552;
  }
  v318 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v237, v238);
  v13 = (*(_DWORD *)v237)-- == 1;
  if ( !v13 )
    goto LABEL_543;
LABEL_549:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v237 + 8) + 48LL))(v237);
  if ( !v238 )
    goto LABEL_554;
LABEL_552:
  v13 = (*(_DWORD *)v238)-- == 1;
  if ( v13 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v238 + 8) + 48LL))(v238);
LABEL_554:
  v239 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v240 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
  v241 = (_DWORD *)v8[32];
  v242 = v240;
  if ( v241 )
  {
    ++*v241;
    v242 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
  }
  v292 = v241;
  v243 = v304;
  if ( v304 )
    ++*v304;
  v244 = v242(0, v243, 0xFFFFFFFFLL, 0);
  v245 = (_DWORD *)v8[33];
  if ( v245 )
    ++*v245;
  v294 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v289 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
  v246 = v8[6];
  v282 = v235;
  v286 = v239;
  v320 = v245;
  if ( v246 )
  {
    ++*(_DWORD *)v246;
    v319 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v298, v246, 1);
    v13 = (*(_DWORD *)v246)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v246 + 8) + 48LL))(v246);
  }
  else
  {
    v319 = 0;
  }
  v247 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v248 = v301;
  if ( v301 )
    ++*v301;
  v249 = v8[30];
  v297 = v244;
  if ( v249 )
  {
    ++*(_DWORD *)v249;
    if ( v248 )
    {
      v250 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v248, v249);
      v13 = (*v248)-- == 1;
      if ( v13 )
        goto LABEL_569;
LABEL_573:
      if ( !v249 )
        goto LABEL_578;
    }
    else
    {
      v250 = 0;
    }
LABEL_576:
    v13 = (*(_DWORD *)v249)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v249 + 8) + 48LL))(v249);
    goto LABEL_578;
  }
  v250 = 0;
  if ( v248 )
  {
    v13 = (*v248)-- == 1;
    if ( !v13 )
      goto LABEL_573;
LABEL_569:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v248 + 1) + 48LL))(v248);
    if ( v249 )
      goto LABEL_576;
  }
LABEL_578:
  LODWORD(v11) = 1;
  v251 = v247(1, 1, v250);
  v6 = 0;
  v252 = v294(0, v319, 1, 0, v251, 0);
  v253 = v289(0, v252, 0xFFFFFFFFLL, 0);
  v254 = ((__int64 (__fastcall *)(__int64, _DWORD *, __int64, _DWORD *, __int64))v240)(4, v292, v297, v320, v253);
  v255 = v286(1, 1, v254);
  v256 = v282(0, v318, 1, 0, v255, 0);
  if ( v256 )
  {
    v13 = (*(_DWORD *)v256)-- == 1;
    if ( v13 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v256 + 8) + 48LL))(v256);
    v257 = v301;
    if ( v301 )
      ++*v301;
    v258 = *v8;
    if ( *v8 )
      ++*(_DWORD *)v258;
    v259 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
    v260 = v259;
    if ( v257 && v258 && v259 )
    {
      v261 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v257, v258, v259);
      v13 = (*v257)-- == 1;
      if ( v13 )
        goto LABEL_592;
    }
    else
    {
      v261 = -1;
      if ( v257 )
      {
        v13 = (*v257)-- == 1;
        if ( v13 )
LABEL_592:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v257 + 1) + 48LL))(v257);
      }
    }
    if ( v258 )
    {
      v13 = (*(_DWORD *)v258)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v258 + 8) + 48LL))(v258);
    }
    if ( v260 )
    {
      v13 = (*(_DWORD *)v260)-- == 1;
      if ( v13 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v260 + 8) + 48LL))(v260);
    }
    if ( !v261 )
      v234 = 0;
    v6 = 0;
    LODWORD(v11) = v234;
  }
LABEL_602:
  v15 = v301;
  if ( !v301 )
    goto LABEL_603;
LABEL_29:
  v13 = (*v15)-- == 1;
  if ( !v13 )
    goto LABEL_603;
  (*(void (**)(void))(*((_QWORD *)v15 + 1) + 48LL))();
  v16 = v302;
  if ( v302 )
    goto LABEL_604;
LABEL_606:
  v262 = v303;
  if ( v303 )
  {
    v13 = (*v303)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v262 + 1) + 48LL))();
  }
  v263 = v304;
  if ( v304 )
  {
    v13 = (*v304)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v263 + 1) + 48LL))();
  }
  v264 = v305;
  if ( v305 )
  {
    v13 = (*v305)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v264 + 1) + 48LL))();
  }
  v265 = v306;
  if ( v306 )
  {
    v13 = (*v306)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v265 + 1) + 48LL))();
  }
  v266 = v307;
  if ( v307 )
  {
    v13 = (*v307)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v266 + 1) + 48LL))();
  }
  v267 = v308;
  if ( v308 )
  {
    v13 = (*v308)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v267 + 1) + 48LL))();
  }
  v268 = v309;
  if ( v309 )
  {
    v13 = (*v309)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v268 + 1) + 48LL))();
  }
  v269 = v310;
  if ( v310 )
  {
    v13 = (*v310)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v269 + 1) + 48LL))();
  }
  v270 = v311;
  if ( v311 )
  {
    v13 = (*v311)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v270 + 1) + 48LL))();
  }
  v271 = v312;
  if ( v312 )
  {
    v13 = (*v312)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v271 + 1) + 48LL))();
  }
  v272 = v313;
  if ( v313 )
  {
    v13 = (*v313)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v272 + 1) + 48LL))();
  }
  v273 = v314;
  if ( v314 )
  {
    v13 = (*v314)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v273 + 1) + 48LL))();
  }
  v274 = v315;
  if ( v315 )
  {
    v13 = (*v315)-- == 1;
    if ( v13 )
      (*(void (**)(void))(*((_QWORD *)v274 + 1) + 48LL))();
  }
  v275 = v316;
  if ( !v316 || (v13 = *v316 == 1, --*v316, !v13) )
  {
    v276 = v317;
    if ( v317 )
      goto LABEL_648;
LABEL_649:
    if ( (_DWORD)v11 )
      goto LABEL_650;
LABEL_655:
    if ( (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() )
      (*(void (**)(void))(qword_1800DEEA0 + 288))();
    goto LABEL_657;
  }
  (*(void (**)(void))(*((_QWORD *)v275 + 1) + 48LL))();
  v276 = v317;
  if ( !v317 )
    goto LABEL_649;
LABEL_648:
  v13 = (*v276)-- == 1;
  if ( !v13 )
    goto LABEL_649;
  (*(void (**)(void))(*((_QWORD *)v276 + 1) + 48LL))();
  if ( !(_DWORD)v11 )
    goto LABEL_655;
LABEL_650:
  if ( (_DWORD)v11 == 1 )
  {
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
LABEL_657:
  if ( !v6 )
  {
    v6 = *(_QWORD **)(qword_1800DEEA0 + 224);
    if ( v6 )
    {
      ++*(_DWORD *)v6;
      return v6;
    }
    return 0;
  }
  return v6;
}
