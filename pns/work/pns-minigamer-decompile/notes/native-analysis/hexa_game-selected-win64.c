// 0x18001ed20 MergingLogic__apply_card_master_burn_immediately

void *__fastcall MergingLogic__apply_card_master_burn_immediately(void *frame, void *args)
{
  _QWORD *v4; // r15
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  __int64 (__fastcall *v6)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  _DWORD *v7; // rbx
  __int64 v8; // rdi
  __int64 v9; // rsi
  __int64 v10; // rdi
  __int64 v11; // rbx
  __int64 v12; // rsi
  __int64 v13; // r14
  __int64 (__fastcall *v14)(__int64, __int64, __int64); // rbp
  _DWORD *v15; // rdi
  __int64 v16; // rsi
  __int64 v17; // rbx
  int v18; // r13d
  __int64 v19; // rax
  _DWORD *v20; // rsi
  __int64 v21; // rax
  _DWORD *v22; // rdi
  _DWORD *v23; // rcx
  int v24; // esi
  bool v25; // zf
  __int64 v26; // rsi
  _DWORD *v27; // rcx
  _DWORD *v28; // rcx
  int v29; // eax
  int v30; // edi
  __int64 (__fastcall *v31)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v32; // rdi
  __int64 v33; // rsi
  __int64 (__fastcall *v34)(_BYTE *, __int64, __int64, __int64); // rbp
  _DWORD *v35; // rsi
  __int64 v36; // rdi
  __int64 v37; // r14
  _DWORD *v38; // rbx
  __int64 v39; // rsi
  __int64 v40; // rdi
  _DWORD *v41; // rsi
  __int64 v42; // rbx
  __int64 v43; // rdi
  __int64 v44; // rbx
  __int64 v45; // rsi
  __int64 v46; // rax
  _DWORD *v47; // rcx
  __int64 v49; // rbx
  __int64 v50; // r14
  __int64 (__fastcall *v51)(__int64, __int64, __int64); // rbp
  _DWORD *v52; // rsi
  __int64 v53; // rbx
  __int64 v54; // rdi
  __int64 v55; // rsi
  __int64 v56; // rbx
  __int64 v57; // rax
  _BYTE v58[8]; // [rsp+30h] [rbp-78h] BYREF
  __int64 v59; // [rsp+38h] [rbp-70h]
  _QWORD *v60; // [rsp+48h] [rbp-60h]
  _DWORD *v61; // [rsp+50h] [rbp-58h] BYREF
  _DWORD *v62; // [rsp+58h] [rbp-50h]
  _DWORD *v63; // [rsp+60h] [rbp-48h]

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v58, 0, 56);
  v59 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v60 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v58, args, 2, &v61) )
    return 0;
  v6 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v7 = v61;
  if ( v61 )
    ++*v61;
  v8 = v4[3];
  if ( !v8 )
  {
    v9 = 0;
    if ( !v7 )
      goto LABEL_15;
    v25 = (*v7)-- == 1;
    if ( v25 )
    {
LABEL_9:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
      if ( !v8 )
      {
LABEL_15:
        v10 = v4[4];
        if ( v10 )
          goto LABEL_16;
LABEL_22:
        v11 = 0;
        if ( !v9 )
          goto LABEL_26;
        v25 = (*(_DWORD *)v9)-- == 1;
        if ( v25 )
        {
LABEL_18:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v9 + 8) + 48LL))(v9);
          if ( !v10 )
          {
LABEL_26:
            v12 = v4[5];
            if ( v12 )
              goto LABEL_27;
LABEL_33:
            v13 = 0;
            if ( !v11 )
              goto LABEL_37;
            v25 = (*(_DWORD *)v11)-- == 1;
            if ( v25 )
              goto LABEL_29;
LABEL_35:
            if ( !v12 )
              goto LABEL_37;
LABEL_36:
            v25 = (*(_DWORD *)v12)-- == 1;
            if ( !v25 )
              goto LABEL_37;
LABEL_54:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v12 + 8) + 48LL))(v12);
            goto LABEL_37;
          }
          goto LABEL_25;
        }
LABEL_24:
        if ( !v10 )
          goto LABEL_26;
LABEL_25:
        v25 = (*(_DWORD *)v10)-- == 1;
        if ( !v25 )
          goto LABEL_26;
        goto LABEL_32;
      }
      goto LABEL_14;
    }
LABEL_13:
    if ( !v8 )
      goto LABEL_15;
LABEL_14:
    v25 = (*(_DWORD *)v8)-- == 1;
    if ( !v25 )
      goto LABEL_15;
    goto LABEL_21;
  }
  ++*(_DWORD *)v8;
  if ( v7 )
  {
    v9 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v7, v8);
    v25 = (*v7)-- == 1;
    if ( v25 )
      goto LABEL_9;
    goto LABEL_13;
  }
  v9 = 0;
  v25 = (*(_DWORD *)v8)-- == 1;
  if ( !v25 )
    goto LABEL_15;
LABEL_21:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
  v10 = v4[4];
  if ( !v10 )
    goto LABEL_22;
LABEL_16:
  ++*(_DWORD *)v10;
  if ( v9 )
  {
    v11 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v9, v10);
    v25 = (*(_DWORD *)v9)-- == 1;
    if ( v25 )
      goto LABEL_18;
    goto LABEL_24;
  }
  v11 = 0;
  v25 = (*(_DWORD *)v10)-- == 1;
  if ( !v25 )
    goto LABEL_26;
LABEL_32:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
  v12 = v4[5];
  if ( !v12 )
    goto LABEL_33;
LABEL_27:
  ++*(_DWORD *)v12;
  if ( !v11 )
  {
    v13 = 0;
    v25 = (*(_DWORD *)v12)-- == 1;
    if ( !v25 )
      goto LABEL_37;
    goto LABEL_54;
  }
  v13 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v11, v12);
  v25 = (*(_DWORD *)v11)-- == 1;
  if ( !v25 )
    goto LABEL_35;
LABEL_29:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
  if ( v12 )
    goto LABEL_36;
LABEL_37:
  v14 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v15 = v62;
  if ( v62 )
    ++*v62;
  v16 = v4[6];
  if ( !v16 )
  {
    v17 = 0;
    if ( !v15 )
      goto LABEL_48;
    v25 = (*v15)-- == 1;
    if ( v25 )
      goto LABEL_42;
LABEL_46:
    if ( !v16 )
      goto LABEL_48;
LABEL_47:
    v25 = (*(_DWORD *)v16)-- == 1;
    if ( !v25 )
      goto LABEL_48;
LABEL_56:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
    goto LABEL_48;
  }
  ++*(_DWORD *)v16;
  if ( !v15 )
  {
    v17 = 0;
    v25 = (*(_DWORD *)v16)-- == 1;
    if ( !v25 )
      goto LABEL_48;
    goto LABEL_56;
  }
  v17 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v15, v16);
  v25 = (*v15)-- == 1;
  if ( !v25 )
    goto LABEL_46;
LABEL_42:
  (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v15 + 1) + 48LL))(v15);
  if ( v16 )
    goto LABEL_47;
LABEL_48:
  v18 = 1;
  v19 = v14(1, 1, v17);
  v20 = 0;
  v21 = v6(0, v13, 1, 0, v19, 0);
  if ( v21 )
  {
    v22 = (_DWORD *)v21;
    v23 = v63;
    v63 = (_DWORD *)v21;
    if ( v23 )
    {
      v25 = (*v23)-- == 1;
      if ( v25 )
      {
        (*(void (**)(void))(*((_QWORD *)v23 + 1) + 48LL))();
        v22 = v63;
        if ( !v63 )
          goto LABEL_133;
      }
      else
      {
        v22 = v63;
        if ( !v63 )
          goto LABEL_133;
      }
    }
    ++*v22;
    v24 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 408))(v22);
    v25 = (*v22)-- == 1;
    if ( v25 )
    {
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v22 + 1) + 48LL))(v22);
      v25 = v24 == 0;
      if ( v24 >= 0 )
      {
LABEL_60:
        if ( v25 )
        {
          v26 = *(_QWORD *)(qword_1800DEEA0 + 232);
          if ( !v26 )
            goto LABEL_133;
        }
        else
        {
          v26 = *(_QWORD *)(qword_1800DEEA0 + 240);
          if ( !v26 )
            goto LABEL_133;
        }
        ++*(_DWORD *)v26;
        v29 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v26);
        if ( v29 < 0 )
          goto LABEL_133;
        if ( v29 )
        {
LABEL_72:
          v30 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v26);
          v25 = (*(_DWORD *)v26)-- == 1;
          if ( v25 )
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
          if ( v30 != -1 )
          {
            v31 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
            if ( v30 )
            {
              v32 = v4[9];
              if ( v32 )
              {
                ++*(_DWORD *)v32;
                v33 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v58, v32, 1);
                v25 = (*(_DWORD *)v32)-- == 1;
                if ( v25 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
              }
              else
              {
                v33 = 0;
              }
              v20 = (_DWORD *)v31(0, v33, 0, 0, 0, 0);
              v18 = 2 - (v20 == 0);
              v27 = v61;
              if ( !v61 )
                goto LABEL_134;
              goto LABEL_66;
            }
            v38 = v61;
            if ( v61 )
              ++*v61;
            v39 = v4[10];
            if ( v39 )
            {
              ++*(_DWORD *)v39;
              if ( !v38 )
              {
                v40 = 0;
LABEL_153:
                v25 = (*(_DWORD *)v39)-- == 1;
                if ( v25 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v39 + 8) + 48LL))(v39);
LABEL_155:
                v49 = v4[11];
                if ( v49 )
                {
                  ++*(_DWORD *)v49;
                  if ( !v40 )
                  {
                    v50 = 0;
LABEL_165:
                    v25 = (*(_DWORD *)v49)-- == 1;
                    if ( v25 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
LABEL_167:
                    v51 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
                    v52 = v61;
                    if ( v61 )
                      ++*v61;
                    v53 = v4[3];
                    if ( v53 )
                    {
                      ++*(_DWORD *)v53;
                      if ( !v52 )
                      {
                        v54 = 0;
LABEL_179:
                        v25 = (*(_DWORD *)v53)-- == 1;
                        if ( v25 )
                          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v53 + 8) + 48LL))(v53);
LABEL_181:
                        v55 = v4[4];
                        if ( v55 )
                        {
                          ++*(_DWORD *)v55;
                          if ( !v54 )
                          {
                            v56 = 0;
LABEL_191:
                            v25 = (*(_DWORD *)v55)-- == 1;
                            if ( v25 )
                              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v55 + 8) + 48LL))(v55);
LABEL_193:
                            if ( v62 )
                              ++*v62;
                            v57 = v51(1, 2, v56);
                            v20 = (_DWORD *)v31(0, v50, 1, 0, v57, 0);
                            v18 = 2 - (v20 == 0);
                            v27 = v61;
                            if ( !v61 )
                              goto LABEL_134;
                            goto LABEL_66;
                          }
                          v56 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v54, v55);
                          v25 = (*(_DWORD *)v54)-- == 1;
                          if ( v25 )
                          {
LABEL_184:
                            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v54 + 8) + 48LL))(v54);
                            if ( !v55 )
                              goto LABEL_193;
                            goto LABEL_191;
                          }
                        }
                        else
                        {
                          v56 = 0;
                          if ( !v54 )
                            goto LABEL_193;
                          v25 = (*(_DWORD *)v54)-- == 1;
                          if ( v25 )
                            goto LABEL_184;
                        }
                        if ( !v55 )
                          goto LABEL_193;
                        goto LABEL_191;
                      }
                      v54 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v52, v53);
                      v25 = (*v52)-- == 1;
                      if ( v25 )
                      {
LABEL_172:
                        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v52 + 1) + 48LL))(v52);
                        if ( !v53 )
                          goto LABEL_181;
                        goto LABEL_179;
                      }
                    }
                    else
                    {
                      v54 = 0;
                      if ( !v52 )
                        goto LABEL_181;
                      v25 = (*v52)-- == 1;
                      if ( v25 )
                        goto LABEL_172;
                    }
                    if ( !v53 )
                      goto LABEL_181;
                    goto LABEL_179;
                  }
                  v50 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v40, v49);
                  v25 = (*(_DWORD *)v40)-- == 1;
                  if ( v25 )
                  {
LABEL_158:
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v40 + 8) + 48LL))(v40);
                    if ( !v49 )
                      goto LABEL_167;
                    goto LABEL_165;
                  }
                }
                else
                {
                  v50 = 0;
                  if ( !v40 )
                    goto LABEL_167;
                  v25 = (*(_DWORD *)v40)-- == 1;
                  if ( v25 )
                    goto LABEL_158;
                }
                if ( !v49 )
                  goto LABEL_167;
                goto LABEL_165;
              }
              v40 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v38, v39);
              v25 = (*v38)-- == 1;
              if ( v25 )
              {
LABEL_93:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v38 + 1) + 48LL))(v38);
                if ( !v39 )
                  goto LABEL_155;
                goto LABEL_153;
              }
            }
            else
            {
              v40 = 0;
              if ( !v38 )
                goto LABEL_155;
              v25 = (*v38)-- == 1;
              if ( v25 )
                goto LABEL_93;
            }
            if ( !v39 )
              goto LABEL_155;
            goto LABEL_153;
          }
LABEL_133:
          v20 = 0;
          v27 = v61;
          if ( !v61 )
            goto LABEL_134;
          goto LABEL_66;
        }
        v25 = (*(_DWORD *)v26)-- == 1;
        if ( v25 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
        v34 = *(__int64 (__fastcall **)(_BYTE *, __int64, __int64, __int64))(qword_1800DEEA0 + 64);
        v35 = v63;
        if ( v63 )
          ++*v63;
        v36 = v4[7];
        if ( v36 )
        {
          ++*(_DWORD *)v36;
          if ( !v35 )
          {
            v37 = 0;
LABEL_103:
            v25 = (*(_DWORD *)v36)-- == 1;
            if ( v25 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
LABEL_105:
            v41 = v61;
            if ( v61 )
              ++*v61;
            v42 = v4[3];
            if ( v42 )
            {
              ++*(_DWORD *)v42;
              if ( !v41 )
              {
                v43 = 0;
LABEL_117:
                v25 = (*(_DWORD *)v42)-- == 1;
                if ( v25 )
                  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
LABEL_119:
                v44 = v4[8];
                if ( v44 )
                {
                  ++*(_DWORD *)v44;
                  if ( !v43 )
                  {
                    v45 = 0;
LABEL_129:
                    v25 = (*(_DWORD *)v44)-- == 1;
                    if ( v25 )
                      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44);
LABEL_131:
                    v46 = v34(v58, 6, v37, v45);
                    if ( !v46 )
                      goto LABEL_133;
                    v26 = v46;
                    if ( (*(int (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v46) < 0 )
                      goto LABEL_133;
                    goto LABEL_72;
                  }
                  v45 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v43, v44);
                  v25 = (*(_DWORD *)v43)-- == 1;
                  if ( v25 )
                  {
LABEL_122:
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v43 + 8) + 48LL))(v43);
                    if ( !v44 )
                      goto LABEL_131;
                    goto LABEL_129;
                  }
                }
                else
                {
                  v45 = 0;
                  if ( !v43 )
                    goto LABEL_131;
                  v25 = (*(_DWORD *)v43)-- == 1;
                  if ( v25 )
                    goto LABEL_122;
                }
                if ( !v44 )
                  goto LABEL_131;
                goto LABEL_129;
              }
              v43 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v41, v42);
              v25 = (*v41)-- == 1;
              if ( v25 )
              {
LABEL_110:
                (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v41 + 1) + 48LL))(v41);
                if ( !v42 )
                  goto LABEL_119;
                goto LABEL_117;
              }
            }
            else
            {
              v43 = 0;
              if ( !v41 )
                goto LABEL_119;
              v25 = (*v41)-- == 1;
              if ( v25 )
                goto LABEL_110;
            }
            if ( !v42 )
              goto LABEL_119;
            goto LABEL_117;
          }
          v37 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 392))(v35, v36);
          v25 = (*v35)-- == 1;
          if ( v25 )
          {
LABEL_86:
            (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v35 + 1) + 48LL))(v35);
            if ( !v36 )
              goto LABEL_105;
            goto LABEL_103;
          }
        }
        else
        {
          v37 = 0;
          if ( !v35 )
            goto LABEL_105;
          v25 = (*v35)-- == 1;
          if ( v25 )
            goto LABEL_86;
        }
        if ( !v36 )
          goto LABEL_105;
        goto LABEL_103;
      }
    }
    else
    {
      v25 = v24 == 0;
      if ( v24 >= 0 )
        goto LABEL_60;
    }
    v20 = 0;
  }
  v27 = v61;
  if ( !v61 )
    goto LABEL_134;
LABEL_66:
  v25 = (*v27)-- == 1;
  if ( v25 )
  {
    (*(void (**)(void))(*((_QWORD *)v27 + 1) + 48LL))();
    v28 = v62;
    if ( !v62 )
      goto LABEL_136;
    goto LABEL_135;
  }
LABEL_134:
  v28 = v62;
  if ( !v62 )
    goto LABEL_136;
LABEL_135:
  v25 = (*v28)-- == 1;
  if ( v25 )
  {
    (*(void (**)(void))(*((_QWORD *)v28 + 1) + 48LL))();
    v47 = v63;
    if ( !v63 )
      goto LABEL_138;
    goto LABEL_137;
  }
LABEL_136:
  v47 = v63;
  if ( !v63 )
    goto LABEL_138;
LABEL_137:
  v25 = (*v47)-- == 1;
  if ( v25 )
  {
    (*(void (**)(void))(*((_QWORD *)v47 + 1) + 48LL))();
    if ( v18 == 1 )
      goto LABEL_139;
    goto LABEL_145;
  }
LABEL_138:
  if ( v18 == 1 )
  {
LABEL_139:
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
LABEL_145:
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


// 0x18006b050 HexaSortGame__check_and_unlock_by_score

void *__fastcall HexaSortGame__check_and_unlock_by_score(void *frame, void *args)
{
  __int64 v4; // rdi
  unsigned int (__fastcall *v5)(char *, void *, __int64, _DWORD **); // rax
  _DWORD *v6; // rsi
  __int64 v8; // rax
  unsigned __int64 v9; // r14
  _DWORD *v10; // rcx
  bool v11; // zf
  __int64 v12; // rax
  _QWORD *v13; // rdi
  _DWORD *v14; // rcx
  __int64 (__fastcall *v15)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r15
  __int64 v16; // rsi
  __int64 v17; // r13
  __int64 (__fastcall *v18)(__int64, __int64, __int64); // r12
  _DWORD *v19; // rbp
  __int64 v20; // rbx
  __int64 v21; // rsi
  __int64 v22; // rbx
  __int64 v23; // rbp
  __int64 v24; // rax
  __int64 v25; // rax
  __int64 v26; // rax
  __int64 v27; // rdi
  __int64 v28; // rax
  __int64 v29; // r12
  __int64 v30; // rax
  __int64 v31; // rbp
  _BOOL8 v32; // r13
  _DWORD *v33; // rcx
  _DWORD *v34; // rcx
  __int64 (__fastcall *v35)(char *, __int64, __int64); // rsi
  _DWORD *v36; // rdi
  __int64 v37; // rbp
  __int64 v38; // rbx
  _DWORD *v39; // r9
  __int64 v40; // rax
  __int64 v41; // rdi
  int v42; // ebx
  __int64 (__fastcall *v43)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rsi
  _DWORD *v44; // rdi
  __int64 v45; // rbx
  __int64 v46; // rbp
  __int64 (__fastcall *v47)(__int64, __int64); // rax
  __int64 v48; // rax
  __int64 v49; // rax
  int v50; // r13d
  _DWORD *v51; // rcx
  _DWORD *v52; // rcx
  _DWORD *v53; // rcx
  _DWORD *v54; // rcx
  _DWORD *v55; // rcx
  _DWORD *v56; // rcx
  _DWORD *v57; // rcx
  _DWORD *v58; // rcx
  _DWORD *v59; // rsi
  __int64 v60; // rax
  _DWORD *v61; // r15
  __int64 v62; // rax
  _QWORD *v63; // rbp
  _DWORD *v64; // rcx
  __int64 v65; // rax
  _DWORD *v66; // rbx
  __int64 v67; // rdi
  __int64 v68; // rsi
  _DWORD *v69; // rdi
  int v70; // ebx
  __int64 v71; // rsi
  __int64 v72; // rdi
  __int64 v73; // rsi
  __int64 (__fastcall *v74)(__int64, __int64, __int64); // rdi
  __int64 (__fastcall *v75)(__int64, _DWORD *, __int64, _DWORD *, __int64); // rbx
  _DWORD *v76; // r15
  _DWORD *v77; // rdx
  __int64 v78; // r12
  _DWORD *v79; // rsi
  __int64 (__fastcall *v80)(_QWORD, __int64, __int64, _QWORD); // rbp
  _DWORD *v81; // r14
  __int64 v82; // rbx
  __int64 v83; // rdi
  __int64 v84; // rax
  __int64 v85; // rax
  __int64 v86; // rax
  __int64 v87; // rax
  int v88; // r13d
  __int64 v89; // rax
  _DWORD *v90; // rcx
  __int64 (__fastcall *v91)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r12
  __int64 v92; // rsi
  __int64 v93; // rax
  __int64 (__fastcall *v94)(__int64, __int64, __int64); // r15
  _DWORD *v95; // rbp
  __int64 v96; // rbx
  __int64 v97; // rsi
  __int64 v98; // rbx
  __int64 v99; // rbp
  __int64 v100; // rax
  __int64 v101; // rax
  __int64 v102; // rax
  __int64 v103; // rdi
  __int64 v104; // rax
  __int64 v105; // r12
  __int64 v106; // rax
  __int64 v107; // rbp
  _DWORD *v108; // rcx
  _DWORD *v109; // rcx
  __int64 (__fastcall *v110)(char *, __int64, __int64); // rsi
  _DWORD *v111; // rdi
  __int64 v112; // rbp
  __int64 v113; // rbx
  __int64 v114; // rax
  __int64 v115; // rdi
  int v116; // ebx
  __int64 (__fastcall *v117)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rsi
  _DWORD *v118; // rdi
  __int64 v119; // rbx
  __int64 v120; // rbp
  __int64 (__fastcall *v121)(__int64, __int64); // rax
  __int64 v122; // rax
  __int64 v123; // rax
  _DWORD *v124; // rsi
  __int64 v125; // rax
  _DWORD *v126; // r12
  char *v127; // r13
  __int64 v128; // rax
  _DWORD *v129; // rcx
  __int64 (__fastcall *v130)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // r14
  _DWORD *v131; // rbx
  __int64 v132; // rbp
  __int64 v133; // rsi
  __int64 v134; // rbp
  __int64 v135; // rbx
  __int64 v136; // rax
  __int64 v137; // rdi
  __int64 v138; // rax
  __int64 v139; // r12
  __int64 v140; // rax
  _DWORD *v141; // rcx
  char *v142; // r15
  _DWORD *v143; // rcx
  __int64 (__fastcall *v144)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 (__fastcall *v145)(char *, __int64, __int64); // rsi
  _DWORD *v146; // rdi
  __int64 v147; // rbx
  __int64 v148; // rbp
  __int64 (__fastcall *v149)(__int64, __int64); // rax
  _DWORD *v150; // r8
  __int64 v151; // rax
  __int64 v152; // rax
  __int64 v153; // rax
  __int64 v154; // rdi
  int v155; // ebx
  __int64 (__fastcall *v156)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // rsi
  _DWORD *v157; // rdi
  __int64 v158; // rbx
  __int64 v159; // rbp
  __int64 (__fastcall *v160)(__int64, __int64); // rax
  __int64 v161; // rax
  __int64 v162; // rax
  __int64 v163; // rdi
  __int64 v164; // rbp
  __int64 v165; // rbx
  __int64 (__fastcall *v166)(__int64, _DWORD *, _DWORD *, unsigned __int64, __int64, _DWORD *, __int64); // rbp
  __int64 (__fastcall *v167)(__int64, __int64, __int64); // rax
  _DWORD *v168; // rdx
  _DWORD *v169; // rax
  __int64 (__fastcall *v170)(_QWORD, _DWORD *, __int64, _QWORD); // rax
  _DWORD *v171; // rdx
  _DWORD *v172; // rsi
  __int64 (__fastcall *v173)(_QWORD, __int64, __int64, _QWORD); // r13
  _DWORD *v174; // rbp
  __int64 v175; // rbx
  __int64 v176; // rdi
  __int64 v177; // rax
  __int64 v178; // rax
  __int64 v179; // rax
  __int64 v180; // rax
  _DWORD *v181; // rdi
  __int64 v182; // rbx
  __int64 v183; // rsi
  _DWORD *v184; // rbx
  int v185; // ebp
  _QWORD *v186; // [rsp+38h] [rbp-110h]
  __int64 (__fastcall *v187)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // [rsp+40h] [rbp-108h]
  __int64 v188; // [rsp+40h] [rbp-108h]
  _DWORD *v189; // [rsp+40h] [rbp-108h]
  __int64 v190; // [rsp+48h] [rbp-100h]
  __int64 (__fastcall *v191)(__int64, __int64, __int64); // [rsp+48h] [rbp-100h]
  char v192[8]; // [rsp+50h] [rbp-F8h] BYREF
  __int64 v193; // [rsp+58h] [rbp-F0h]
  __int64 v194; // [rsp+68h] [rbp-E0h]
  _DWORD *v195; // [rsp+70h] [rbp-D8h] BYREF
  _DWORD *v196; // [rsp+78h] [rbp-D0h]
  _DWORD *v197; // [rsp+80h] [rbp-C8h]
  _DWORD *v198; // [rsp+88h] [rbp-C0h]
  _DWORD *v199; // [rsp+90h] [rbp-B8h]
  _DWORD *v200; // [rsp+98h] [rbp-B0h]
  _DWORD *v201; // [rsp+A0h] [rbp-A8h]
  _DWORD *v202; // [rsp+A8h] [rbp-A0h]
  _DWORD *v203; // [rsp+B0h] [rbp-98h]
  __int64 (__fastcall *v204)(__int64, __int64, __int64); // [rsp+B8h] [rbp-90h]
  _DWORD *v205; // [rsp+C0h] [rbp-88h] BYREF
  _DWORD *v206; // [rsp+C8h] [rbp-80h]
  __int64 v207; // [rsp+D0h] [rbp-78h]
  __int64 (__fastcall *v208)(__int64, _DWORD *, __int64, _DWORD *, __int64); // [rsp+D8h] [rbp-70h]
  __int64 v209; // [rsp+E0h] [rbp-68h]
  __int64 (__fastcall *v210)(__int64, __int64 (__fastcall *)(__int64, __int64, __int64), _DWORD *, unsigned __int64, __int64, _DWORD *, __int64); // [rsp+E8h] [rbp-60h]

  (*(void (__fastcall **)(char *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v192, 0, 96);
  v193 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = *((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v194 = v4;
  v5 = *(unsigned int (__fastcall **)(char *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v192, args, 1, &v195) )
    return 0;
  v6 = 0;
  v8 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
  LODWORD(v9) = 1;
  if ( !v8 )
    goto LABEL_103;
  v10 = v196;
  v196 = (_DWORD *)v8;
  if ( v10 )
  {
    v11 = (*v10)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v10 + 1) + 48LL))();
  }
  v6 = 0;
  v12 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
  if ( !v12 )
    goto LABEL_103;
  v13 = (_QWORD *)(v4 + 24);
  v14 = v197;
  v197 = (_DWORD *)v12;
  if ( v14 )
  {
    v11 = (*v14)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v14 + 1) + 48LL))();
  }
  v15 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v16 = *v13;
  if ( *v13 )
  {
    ++*(_DWORD *)v16;
    v17 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v192, v16, 1);
    v11 = (*(_DWORD *)v16)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v16 + 8) + 48LL))(v16);
  }
  else
  {
    v17 = 0;
  }
  v18 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v9 = *(_QWORD *)(qword_1800DEEA0 + 48);
  v19 = v195;
  if ( v195 )
    ++*v195;
  v20 = v13[1];
  if ( !v20 )
  {
    v21 = 0;
    if ( !v19 )
      goto LABEL_29;
    v11 = (*v19)-- == 1;
    if ( v11 )
    {
LABEL_23:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v19 + 1) + 48LL))(v19);
      if ( !v20 )
      {
LABEL_29:
        v22 = v13[2];
        if ( v22 )
          goto LABEL_30;
LABEL_36:
        v23 = 0;
        if ( !v21 )
          goto LABEL_40;
        v11 = (*(_DWORD *)v21)-- == 1;
        if ( v11 )
          goto LABEL_32;
LABEL_38:
        if ( !v22 )
          goto LABEL_40;
LABEL_39:
        v11 = (*(_DWORD *)v22)-- == 1;
        if ( !v11 )
          goto LABEL_40;
LABEL_96:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v22 + 8) + 48LL))(v22);
        goto LABEL_40;
      }
      goto LABEL_28;
    }
LABEL_27:
    if ( !v20 )
      goto LABEL_29;
LABEL_28:
    v11 = (*(_DWORD *)v20)-- == 1;
    if ( !v11 )
      goto LABEL_29;
    goto LABEL_35;
  }
  ++*(_DWORD *)v20;
  if ( v19 )
  {
    v21 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v19, v20);
    v11 = (*v19)-- == 1;
    if ( v11 )
      goto LABEL_23;
    goto LABEL_27;
  }
  v21 = 0;
  v11 = (*(_DWORD *)v20)-- == 1;
  if ( !v11 )
    goto LABEL_29;
LABEL_35:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v20 + 8) + 48LL))(v20);
  v22 = v13[2];
  if ( !v22 )
    goto LABEL_36;
LABEL_30:
  ++*(_DWORD *)v22;
  if ( !v21 )
  {
    v23 = 0;
    v11 = (*(_DWORD *)v22)-- == 1;
    if ( !v11 )
      goto LABEL_40;
    goto LABEL_96;
  }
  v23 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v21, v22);
  v11 = (*(_DWORD *)v21)-- == 1;
  if ( !v11 )
    goto LABEL_38;
LABEL_32:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
  if ( v22 )
    goto LABEL_39;
LABEL_40:
  v186 = v13;
  v6 = 0;
  v24 = ((__int64 (__fastcall *)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))v9)(0, v23, 0, 0, 0, 0);
  LODWORD(v9) = 1;
  v25 = v18(1, 1, v24);
  v26 = v15(0, v17, 1, 0, v25, 0);
  if ( !v26 )
    goto LABEL_103;
  v27 = v26;
  v28 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 400))(v26);
  if ( !v28 )
    goto LABEL_216;
  v29 = v28;
  v11 = (*(_DWORD *)v27)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v27 + 8) + 48LL))(v27);
  v30 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v29);
  v31 = qword_1800DEEA0;
  if ( v30 )
  {
    while ( 1 )
    {
      LODWORD(v32) = 1;
      if ( (*(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(v31 + 152))(v192, v30, 2, &v205) == -1
        || !v205 )
      {
        goto LABEL_98;
      }
      v33 = v198;
      v198 = v205;
      if ( v33 )
      {
        v11 = (*v33)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v33 + 1) + 48LL))();
      }
      if ( !v206 )
        goto LABEL_98;
      v34 = v199;
      v199 = v206;
      if ( v34 )
      {
        v11 = (*v34)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v34 + 1) + 48LL))();
      }
      v35 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 64);
      v36 = v195;
      if ( v195 )
        ++*v195;
      v37 = v186[3];
      if ( !v37 )
        break;
      ++*(_DWORD *)v37;
      if ( v36 )
      {
        v38 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v36, v37);
        v11 = (*v36)-- == 1;
        if ( v11 )
          goto LABEL_61;
LABEL_65:
        if ( !v37 )
          goto LABEL_67;
        goto LABEL_66;
      }
      v38 = 0;
      v11 = (*(_DWORD *)v37)-- == 1;
      if ( !v11 )
      {
LABEL_67:
        v39 = v199;
        if ( !v199 )
          goto LABEL_69;
LABEL_68:
        ++*v39;
        goto LABEL_69;
      }
LABEL_82:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v37 + 8) + 48LL))(v37);
      v39 = v199;
      if ( v199 )
        goto LABEL_68;
LABEL_69:
      v40 = v35(v192, 5, v38);
      if ( !v40 )
        goto LABEL_98;
      v41 = v40;
      v42 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v40);
      v11 = (*(_DWORD *)v41)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v41 + 8) + 48LL))(v41);
      if ( !v42 )
        goto LABEL_46;
      if ( v42 == -1 )
        goto LABEL_98;
      v43 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v44 = v197;
      if ( v197 )
        ++*v197;
      v45 = v186[4];
      if ( !v45 )
      {
        v46 = 0;
        if ( !v44 )
          goto LABEL_88;
        v11 = (*v44)-- == 1;
        if ( !v11 )
        {
LABEL_86:
          if ( !v45 )
            goto LABEL_88;
          goto LABEL_87;
        }
LABEL_79:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v44 + 1) + 48LL))(v44);
        if ( !v45 )
          goto LABEL_88;
LABEL_87:
        v11 = (*(_DWORD *)v45)-- == 1;
        if ( v11 )
          goto LABEL_94;
        goto LABEL_88;
      }
      ++*(_DWORD *)v45;
      if ( v44 )
      {
        v46 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v44, v45);
        v11 = (*v44)-- == 1;
        if ( !v11 )
          goto LABEL_86;
        goto LABEL_79;
      }
      v46 = 0;
      v11 = (*(_DWORD *)v45)-- == 1;
      if ( v11 )
LABEL_94:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v45 + 8) + 48LL))(v45);
LABEL_88:
      v47 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
      if ( v198 )
        ++*v198;
      LODWORD(v32) = 1;
      v48 = v47(1, 1);
      v49 = v43(0, v46, 1, 0, v48, 0);
      if ( !v49 )
        goto LABEL_98;
      v11 = (*(_DWORD *)v49)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
LABEL_46:
      v30 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v29);
      v31 = qword_1800DEEA0;
      if ( !v30 )
        goto LABEL_97;
    }
    v38 = 0;
    if ( !v36 )
      goto LABEL_67;
    v11 = (*v36)-- == 1;
    if ( !v11 )
      goto LABEL_65;
LABEL_61:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v36 + 1) + 48LL))(v36);
    if ( !v37 )
      goto LABEL_67;
LABEL_66:
    v11 = (*(_DWORD *)v37)-- == 1;
    if ( !v11 )
      goto LABEL_67;
    goto LABEL_82;
  }
LABEL_97:
  v32 = (*(__int64 (**)(void))(v31 + 296))() != 0;
LABEL_98:
  v11 = (*(_DWORD *)v29)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v29 + 8) + 48LL))(v29);
  LODWORD(v9) = 1;
  if ( v32 )
  {
    v6 = 0;
    goto LABEL_103;
  }
  v50 = 1;
  v59 = v197;
  if ( !v197 )
    goto LABEL_216;
  ++*v197;
  v60 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 400))(v59);
  if ( !v60 )
    goto LABEL_216;
  v61 = (_DWORD *)v60;
  v11 = (*v59)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v59 + 1) + 48LL))(v59);
  v62 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 112))(v61);
  v63 = v186;
  if ( v62 )
  {
    v203 = v61;
    v64 = v198;
    v198 = (_DWORD *)v62;
    if ( v64 )
      goto LABEL_142;
    while ( 1 )
    {
      v66 = v195;
      if ( v195 )
        ++*v195;
      v67 = v63[1];
      if ( !v67 )
        break;
      ++*(_DWORD *)v67;
      if ( v66 )
      {
        v68 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v66, v67);
        v11 = (*v66)-- == 1;
        if ( !v11 )
          goto LABEL_153;
LABEL_149:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v66 + 1) + 48LL))(v66);
        if ( !v67 )
          goto LABEL_158;
        goto LABEL_156;
      }
      v68 = 0;
LABEL_156:
      v11 = (*(_DWORD *)v67)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v67 + 8) + 48LL))(v67);
LABEL_158:
      v69 = v198;
      if ( !v198 )
      {
        v70 = -1;
        if ( !v68 )
          goto LABEL_212;
        v11 = (*(_DWORD *)v68)-- == 1;
        if ( !v11 )
        {
LABEL_165:
          if ( !v69 )
            goto LABEL_170;
          goto LABEL_168;
        }
        goto LABEL_161;
      }
      ++*v198;
      if ( v68 )
      {
        v70 = (*(__int64 (__fastcall **)(__int64, _DWORD *))(qword_1800DEEA0 + 376))(v68, v69);
        v11 = (*(_DWORD *)v68)-- == 1;
        if ( !v11 )
          goto LABEL_165;
LABEL_161:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v68 + 8) + 48LL))(v68);
        if ( !v69 )
          goto LABEL_170;
        goto LABEL_168;
      }
      v70 = -1;
LABEL_168:
      v11 = (*v69)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v69 + 1) + 48LL))(v69);
LABEL_170:
      if ( v70 )
        goto LABEL_212;
      v187 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v71 = v63[5];
      if ( v71 )
      {
        ++*(_DWORD *)v71;
        v72 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v192, v71, 1);
        v11 = (*(_DWORD *)v71)-- == 1;
        if ( v11 )
        {
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v71 + 8) + 48LL))(v71);
          v73 = v63[6];
          if ( !v73 )
            goto LABEL_174;
          goto LABEL_180;
        }
      }
      else
      {
        v72 = 0;
      }
      v73 = v63[6];
      if ( !v73 )
      {
LABEL_174:
        v190 = 0;
        if ( !v72 )
          goto LABEL_187;
        v11 = (*(_DWORD *)v72)-- == 1;
        if ( v11 )
        {
LABEL_182:
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v72 + 8) + 48LL))(v72);
          if ( !v73 )
            goto LABEL_187;
          goto LABEL_185;
        }
        goto LABEL_176;
      }
LABEL_180:
      ++*(_DWORD *)v73;
      if ( v72 )
      {
        v190 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v72, v73);
        v11 = (*(_DWORD *)v72)-- == 1;
        if ( v11 )
          goto LABEL_182;
LABEL_176:
        if ( !v73 )
          goto LABEL_187;
        goto LABEL_185;
      }
      v190 = 0;
LABEL_185:
      v11 = (*(_DWORD *)v73)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v73 + 8) + 48LL))(v73);
LABEL_187:
      v74 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
      v75 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 88);
      v76 = (_DWORD *)v63[7];
      v208 = v75;
      if ( v76 )
      {
        ++*v76;
        v75 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 88);
      }
      v77 = v198;
      if ( v198 )
        ++*v198;
      v78 = ((__int64 (__fastcall *)(_QWORD, _DWORD *, __int64, _QWORD))v75)(0, v77, 0xFFFFFFFFLL, 0);
      v79 = (_DWORD *)v63[8];
      if ( v79 )
        ++*v79;
      v80 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
      v81 = v195;
      if ( v195 )
        ++*v195;
      v82 = v186[3];
      v204 = v74;
      if ( !v82 )
      {
        v83 = 0;
        if ( !v81 )
          goto LABEL_207;
        v11 = (*v81)-- == 1;
        if ( !v11 )
        {
LABEL_202:
          if ( !v82 )
            goto LABEL_207;
          goto LABEL_205;
        }
        goto LABEL_198;
      }
      ++*(_DWORD *)v82;
      if ( v81 )
      {
        v83 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v81, v82);
        v11 = (*v81)-- == 1;
        if ( !v11 )
          goto LABEL_202;
LABEL_198:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v81 + 1) + 48LL))(v81);
        if ( !v82 )
          goto LABEL_207;
        goto LABEL_205;
      }
      v83 = 0;
LABEL_205:
      v11 = (*(_DWORD *)v82)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
LABEL_207:
      v84 = v80(0, v83, 0xFFFFFFFFLL, 0);
      v85 = v208(4, v76, v78, v79, v84);
      v86 = v204(1, 1, v85);
      v87 = v187(0, v190, 1, 0, v86, 0);
      if ( !v87 )
      {
        LODWORD(v9) = 1;
        v61 = v203;
        v11 = (*v203)-- == 1;
        if ( v11 )
          goto LABEL_213;
        goto LABEL_214;
      }
      v11 = (*(_DWORD *)v87)-- == 1;
      v61 = v203;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v87 + 8) + 48LL))(v87);
      v65 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 112))(v61);
      v63 = v186;
      if ( !v65 )
        goto LABEL_210;
      v64 = v198;
      v198 = (_DWORD *)v65;
      if ( v64 )
      {
LABEL_142:
        v11 = (*v64)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v64 + 1) + 48LL))();
      }
    }
    v68 = 0;
    if ( !v66 )
      goto LABEL_158;
    v11 = (*v66)-- == 1;
    if ( !v11 )
    {
LABEL_153:
      if ( !v67 )
        goto LABEL_158;
      goto LABEL_156;
    }
    goto LABEL_149;
  }
LABEL_210:
  if ( !(*(__int64 (**)(void))(qword_1800DEEA0 + 296))() )
    v50 = 0;
LABEL_212:
  LODWORD(v9) = v50;
  v11 = (*v61)-- == 1;
  if ( v11 )
LABEL_213:
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v61 + 1) + 48LL))(v61);
LABEL_214:
  if ( (_DWORD)v9 )
    goto LABEL_216;
  v88 = 1;
  v6 = 0;
  v89 = (*(__int64 (__fastcall **)(__int64, _QWORD))(qword_1800DEEA0 + 40))(2, 0);
  if ( !v89 )
  {
    LODWORD(v9) = 1;
    v51 = v195;
    if ( !v195 )
      goto LABEL_106;
    goto LABEL_104;
  }
  v90 = v200;
  v200 = (_DWORD *)v89;
  if ( v90 )
  {
    v11 = (*v90)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v90 + 1) + 48LL))();
  }
  v91 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v92 = *v186;
  if ( *v186 )
  {
    ++*(_DWORD *)v92;
    v93 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v192, v92, 1);
    v11 = (*(_DWORD *)v92)-- == 1;
    v188 = v93;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v92 + 8) + 48LL))(v92);
  }
  else
  {
    v188 = 0;
  }
  v94 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v9 = *(_QWORD *)(qword_1800DEEA0 + 48);
  v95 = v195;
  if ( v195 )
    ++*v195;
  v96 = v186[9];
  if ( !v96 )
  {
    v97 = 0;
    if ( !v95 )
      goto LABEL_244;
    v11 = (*v95)-- == 1;
    if ( v11 )
    {
LABEL_235:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v95 + 1) + 48LL))(v95);
      if ( !v96 )
        goto LABEL_244;
      goto LABEL_242;
    }
LABEL_239:
    if ( !v96 )
      goto LABEL_244;
    goto LABEL_242;
  }
  ++*(_DWORD *)v96;
  if ( v95 )
  {
    v97 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v95, v96);
    v11 = (*v95)-- == 1;
    if ( v11 )
      goto LABEL_235;
    goto LABEL_239;
  }
  v97 = 0;
LABEL_242:
  v11 = (*(_DWORD *)v96)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v96 + 8) + 48LL))(v96);
LABEL_244:
  v98 = v186[2];
  if ( !v98 )
  {
    v99 = 0;
    if ( !v97 )
      goto LABEL_256;
    v11 = (*(_DWORD *)v97)-- == 1;
    if ( v11 )
    {
LABEL_247:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
      if ( !v98 )
        goto LABEL_256;
      goto LABEL_254;
    }
LABEL_251:
    if ( !v98 )
      goto LABEL_256;
    goto LABEL_254;
  }
  ++*(_DWORD *)v98;
  if ( v97 )
  {
    v99 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v97, v98);
    v11 = (*(_DWORD *)v97)-- == 1;
    if ( v11 )
      goto LABEL_247;
    goto LABEL_251;
  }
  v99 = 0;
LABEL_254:
  v11 = (*(_DWORD *)v98)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v98 + 8) + 48LL))(v98);
LABEL_256:
  v6 = 0;
  v100 = ((__int64 (__fastcall *)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))v9)(0, v99, 0, 0, 0, 0);
  LODWORD(v9) = 1;
  v101 = v94(1, 1, v100);
  v102 = v91(0, v188, 1, 0, v101, 0);
  if ( !v102 )
  {
LABEL_103:
    v51 = v195;
    if ( !v195 )
      goto LABEL_106;
    goto LABEL_104;
  }
  v103 = v102;
  v104 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 400))(v102);
  if ( !v104 )
    goto LABEL_216;
  v105 = v104;
  v11 = (*(_DWORD *)v103)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v103 + 8) + 48LL))(v103);
  v106 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v105);
  v107 = qword_1800DEEA0;
  if ( v106 )
  {
    while ( 1 )
    {
      if ( (*(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(v107 + 152))(v192, v106, 2, &v205) == -1
        || !v205 )
      {
        goto LABEL_314;
      }
      v108 = v201;
      v201 = v205;
      if ( v108 )
      {
        v11 = (*v108)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v108 + 1) + 48LL))();
      }
      if ( !v206 )
        goto LABEL_314;
      v109 = v199;
      v199 = v206;
      if ( v109 )
      {
        v11 = (*v109)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v109 + 1) + 48LL))();
      }
      v110 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 64);
      v111 = v195;
      if ( v195 )
        ++*v195;
      v112 = v186[3];
      if ( !v112 )
        break;
      ++*(_DWORD *)v112;
      if ( v111 )
      {
        v113 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v111, v112);
        v11 = (*v111)-- == 1;
        if ( !v11 )
          goto LABEL_281;
LABEL_277:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v111 + 1) + 48LL))(v111);
        if ( !v112 )
          goto LABEL_286;
        goto LABEL_284;
      }
      v113 = 0;
LABEL_284:
      v11 = (*(_DWORD *)v112)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v112 + 8) + 48LL))(v112);
LABEL_286:
      if ( v199 )
        ++*v199;
      v114 = v110(v192, 5, v113);
      if ( !v114 )
        goto LABEL_314;
      v115 = v114;
      v116 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v114);
      v11 = (*(_DWORD *)v115)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v115 + 8) + 48LL))(v115);
      if ( v116 )
      {
        if ( v116 == -1 )
          goto LABEL_314;
        v117 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
        v118 = v200;
        if ( v200 )
          ++*v200;
        v119 = v186[4];
        if ( v119 )
        {
          ++*(_DWORD *)v119;
          if ( v118 )
          {
            v120 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v118, v119);
            v11 = (*v118)-- == 1;
            if ( v11 )
              goto LABEL_298;
LABEL_302:
            if ( !v119 )
              goto LABEL_307;
          }
          else
          {
            v120 = 0;
          }
        }
        else
        {
          v120 = 0;
          if ( !v118 )
            goto LABEL_307;
          v11 = (*v118)-- == 1;
          if ( !v11 )
            goto LABEL_302;
LABEL_298:
          (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v118 + 1) + 48LL))(v118);
          if ( !v119 )
          {
LABEL_307:
            v121 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
            if ( v201 )
              ++*v201;
            v122 = v121(1, 1);
            v123 = v117(0, v120, 1, 0, v122, 0);
            if ( !v123 )
              goto LABEL_314;
            v11 = (*(_DWORD *)v123)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v123 + 8) + 48LL))(v123);
            goto LABEL_262;
          }
        }
        v11 = (*(_DWORD *)v119)-- == 1;
        if ( v11 )
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v119 + 8) + 48LL))(v119);
        goto LABEL_307;
      }
LABEL_262:
      v106 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v105);
      v107 = qword_1800DEEA0;
      if ( !v106 )
        goto LABEL_312;
    }
    v113 = 0;
    if ( !v111 )
      goto LABEL_286;
    v11 = (*v111)-- == 1;
    if ( !v11 )
    {
LABEL_281:
      if ( !v112 )
        goto LABEL_286;
      goto LABEL_284;
    }
    goto LABEL_277;
  }
LABEL_312:
  if ( !(*(__int64 (**)(void))(v107 + 296))() )
    v88 = 0;
LABEL_314:
  v11 = (*(_DWORD *)v105)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v105 + 8) + 48LL))(v105);
  if ( v88 )
  {
    v6 = 0;
    LODWORD(v9) = v88;
    v51 = v195;
    if ( !v195 )
      goto LABEL_106;
    goto LABEL_104;
  }
  v124 = v200;
  if ( !v200 || (++*v200, (v125 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 400))(v124)) == 0) )
  {
LABEL_216:
    v6 = 0;
    v51 = v195;
    if ( !v195 )
      goto LABEL_106;
    goto LABEL_104;
  }
  v126 = (_DWORD *)v125;
  v11 = (*v124)-- == 1;
  if ( v11 )
    (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v124 + 1) + 48LL))(v124);
  v127 = v192;
  v189 = v126;
  while ( 1 )
  {
    v128 = (*(__int64 (__fastcall **)(_DWORD *))(qword_1800DEEA0 + 112))(v126);
    if ( !v128 )
    {
      v9 = (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() != 0;
      v11 = (*v126)-- == 1;
      if ( !v11 )
        goto LABEL_493;
LABEL_487:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v126 + 1) + 48LL))(v126);
      if ( (_DWORD)v9 )
        goto LABEL_216;
      goto LABEL_494;
    }
    v129 = v201;
    v201 = (_DWORD *)v128;
    if ( v129 )
    {
      v11 = (*v129)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v129 + 1) + 48LL))();
    }
    v130 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 48);
    v131 = v195;
    if ( v195 )
      ++*v195;
    v132 = v186[10];
    if ( !v132 )
    {
      v133 = 0;
      if ( !v131 )
        goto LABEL_343;
      v11 = (*v131)-- == 1;
      if ( !v11 )
      {
LABEL_338:
        if ( !v132 )
          goto LABEL_343;
        goto LABEL_341;
      }
      goto LABEL_334;
    }
    ++*(_DWORD *)v132;
    if ( v131 )
    {
      v133 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v131, v132);
      v11 = (*v131)-- == 1;
      if ( !v11 )
        goto LABEL_338;
LABEL_334:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v131 + 1) + 48LL))(v131);
      if ( !v132 )
        goto LABEL_343;
      goto LABEL_341;
    }
    v133 = 0;
LABEL_341:
    v11 = (*(_DWORD *)v132)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v132 + 8) + 48LL))(v132);
LABEL_343:
    v134 = v186[2];
    if ( !v134 )
    {
      v135 = 0;
      if ( !v133 )
        goto LABEL_355;
      v11 = (*(_DWORD *)v133)-- == 1;
      if ( v11 )
      {
LABEL_346:
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v133 + 8) + 48LL))(v133);
        if ( !v134 )
          goto LABEL_355;
        goto LABEL_353;
      }
      goto LABEL_350;
    }
    ++*(_DWORD *)v134;
    if ( v133 )
    {
      v135 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v133, v134);
      v11 = (*(_DWORD *)v133)-- == 1;
      if ( v11 )
        goto LABEL_346;
LABEL_350:
      if ( !v134 )
        goto LABEL_355;
      goto LABEL_353;
    }
    v135 = 0;
LABEL_353:
    v11 = (*(_DWORD *)v134)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v134 + 8) + 48LL))(v134);
LABEL_355:
    v136 = v130(0, v135, 0, 0, 0, 0);
    if ( !v136 || (v137 = v136, (v138 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 400))(v136)) == 0) )
    {
      LODWORD(v9) = 1;
      v126 = v189;
      v11 = (*v189)-- == 1;
      if ( !v11 )
        goto LABEL_493;
      goto LABEL_487;
    }
    v139 = v138;
    v11 = (*(_DWORD *)v137)-- == 1;
    if ( v11 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v137 + 8) + 48LL))(v137);
    do
    {
      v140 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 112))(v139);
      if ( !v140 )
      {
        v9 = (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() != 0;
        v11 = (*(_DWORD *)v139)-- == 1;
        if ( !v11 )
          goto LABEL_459;
        goto LABEL_458;
      }
      LODWORD(v9) = 1;
      if ( (*(unsigned int (__fastcall **)(char *, __int64, __int64, _DWORD **))(qword_1800DEEA0 + 152))(
             v127,
             v140,
             2,
             &v205) == -1
        || !v205 )
      {
        goto LABEL_457;
      }
      v141 = v198;
      v198 = v205;
      if ( v141 )
      {
        v11 = (*v141)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v141 + 1) + 48LL))();
      }
      if ( !v206 )
        goto LABEL_457;
      v142 = v127;
      v143 = v202;
      v202 = v206;
      if ( v143 )
      {
        v11 = (*v143)-- == 1;
        if ( v11 )
          (*(void (**)(void))(*((_QWORD *)v143 + 1) + 48LL))();
      }
      v144 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
      v145 = *(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 64);
      v146 = v202;
      if ( v202 )
        ++*v202;
      v147 = v186[11];
      if ( !v147 )
      {
        v148 = 0;
        if ( !v146 )
          goto LABEL_384;
        v11 = (*v146)-- == 1;
        if ( !v11 )
        {
LABEL_379:
          if ( !v147 )
            goto LABEL_384;
          goto LABEL_382;
        }
        goto LABEL_375;
      }
      ++*(_DWORD *)v147;
      if ( v146 )
      {
        v148 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v146, v147);
        v11 = (*v146)-- == 1;
        if ( !v11 )
          goto LABEL_379;
LABEL_375:
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v146 + 1) + 48LL))(v146);
        if ( !v147 )
          goto LABEL_384;
        goto LABEL_382;
      }
      v148 = 0;
LABEL_382:
      v11 = (*(_DWORD *)v147)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v147 + 8) + 48LL))(v147);
LABEL_384:
      v149 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
      v150 = (_DWORD *)v186[12];
      if ( v150 )
        ++*v150;
      v151 = v149(1, 1);
      v152 = v144(0, v148, 1, 0, v151, 0);
      if ( v201 )
        ++*v201;
      v127 = v142;
      v153 = v145(v142, 2, v152);
      if ( !v153 )
        goto LABEL_457;
      v154 = v153;
      v155 = (*(__int64 (__fastcall **)(__int64))(qword_1800DEEA0 + 408))(v153);
      v11 = (*(_DWORD *)v154)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v154 + 8) + 48LL))(v154);
    }
    while ( !v155 );
    if ( v155 == -1 )
      goto LABEL_457;
    v156 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
    v157 = v196;
    if ( v196 )
      ++*v196;
    v158 = v186[4];
    if ( v158 )
    {
      ++*(_DWORD *)v158;
      if ( v157 )
      {
        v159 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v157, v158);
        v11 = (*v157)-- == 1;
        if ( v11 )
          goto LABEL_399;
LABEL_403:
        if ( !v158 )
          goto LABEL_408;
      }
      else
      {
        v159 = 0;
      }
LABEL_406:
      v11 = (*(_DWORD *)v158)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v158 + 8) + 48LL))(v158);
      goto LABEL_408;
    }
    v159 = 0;
    if ( v157 )
    {
      v11 = (*v157)-- == 1;
      if ( !v11 )
        goto LABEL_403;
LABEL_399:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v157 + 1) + 48LL))(v157);
      if ( v158 )
        goto LABEL_406;
    }
LABEL_408:
    v160 = *(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 40);
    if ( v198 )
      ++*v198;
    LODWORD(v9) = 1;
    v161 = v160(1, 1);
    v162 = v156(0, v159, 1, 0, v161, 0);
    v127 = v142;
    if ( v162 )
    {
      v11 = (*(_DWORD *)v162)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v162 + 8) + 48LL))(v162);
      v208 = *(__int64 (__fastcall **)(__int64, _DWORD *, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 48);
      v163 = v186[5];
      if ( v163 )
      {
        ++*(_DWORD *)v163;
        v164 = (*(__int64 (__fastcall **)(char *, __int64, __int64))(qword_1800DEEA0 + 96))(v142, v163, 1);
        v11 = (*(_DWORD *)v163)-- == 1;
        if ( v11 )
        {
          (*(void (__fastcall **)(__int64))(*(_QWORD *)(v163 + 8) + 48LL))(v163);
          v165 = v186[6];
          if ( !v165 )
            goto LABEL_416;
LABEL_422:
          ++*(_DWORD *)v165;
          if ( !v164 )
          {
            v207 = 0;
            goto LABEL_427;
          }
          v207 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v164, v165);
          v11 = (*(_DWORD *)v164)-- == 1;
          if ( v11 )
          {
LABEL_424:
            (*(void (__fastcall **)(__int64))(*(_QWORD *)(v164 + 8) + 48LL))(v164);
            if ( !v165 )
              goto LABEL_429;
LABEL_427:
            v11 = (*(_DWORD *)v165)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v165 + 8) + 48LL))(v165);
LABEL_429:
            v191 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
            v166 = *(__int64 (__fastcall **)(__int64, _DWORD *, _DWORD *, unsigned __int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 88);
            v167 = (__int64 (__fastcall *)(__int64, __int64, __int64))v186[13];
            v210 = v166;
            v204 = v167;
            if ( v167 )
            {
              ++*(_DWORD *)v204;
              v166 = *(__int64 (__fastcall **)(__int64, _DWORD *, _DWORD *, unsigned __int64, __int64, _DWORD *, __int64))(qword_1800DEEA0 + 88);
            }
            v168 = v201;
            if ( v201 )
              ++*v201;
            v203 = (_DWORD *)((__int64 (__fastcall *)(_QWORD, _DWORD *, __int64, _QWORD))v166)(0, v168, 0xFFFFFFFFLL, 0);
            v169 = (_DWORD *)v186[14];
            v9 = (unsigned __int64)v169;
            if ( v169 )
              ++*v169;
            v170 = *(__int64 (__fastcall **)(_QWORD, _DWORD *, __int64, _QWORD))(qword_1800DEEA0 + 88);
            v171 = v198;
            if ( v198 )
              ++*v198;
            v209 = v170(0, v171, 0xFFFFFFFFLL, 0);
            v172 = (_DWORD *)v186[8];
            if ( v172 )
              ++*v172;
            v173 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD))(qword_1800DEEA0 + 88);
            v174 = v195;
            if ( v195 )
              ++*v195;
            v175 = v186[3];
            if ( v175 )
            {
              ++*(_DWORD *)v175;
              if ( v174 )
              {
                v176 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v174, v175);
                v11 = (*v174)-- == 1;
                if ( v11 )
                  goto LABEL_444;
LABEL_448:
                if ( !v175 )
                  goto LABEL_453;
              }
              else
              {
                v176 = 0;
              }
            }
            else
            {
              v176 = 0;
              if ( !v174 )
                goto LABEL_453;
              v11 = (*v174)-- == 1;
              if ( !v11 )
                goto LABEL_448;
LABEL_444:
              (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v174 + 1) + 48LL))(v174);
              if ( !v175 )
              {
LABEL_453:
                v177 = v173(0, v176, 0xFFFFFFFFLL, 0);
                v178 = v210(6, v204, v203, v9, v209, v172, v177);
                LODWORD(v9) = 1;
                v179 = v191(1, 1, v178);
                v180 = ((__int64 (__fastcall *)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))v208)(
                         0,
                         v207,
                         1,
                         0,
                         v179,
                         0);
                v127 = v142;
                if ( v180 )
                {
                  LODWORD(v9) = 0;
                  v11 = (*(_DWORD *)v180)-- == 1;
                  if ( v11 )
                    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v180 + 8) + 48LL))(v180);
                  v127 = v142;
                }
                goto LABEL_457;
              }
            }
            v11 = (*(_DWORD *)v175)-- == 1;
            if ( v11 )
              (*(void (__fastcall **)(__int64))(*(_QWORD *)(v175 + 8) + 48LL))(v175);
            goto LABEL_453;
          }
LABEL_418:
          if ( !v165 )
            goto LABEL_429;
          goto LABEL_427;
        }
      }
      else
      {
        v164 = 0;
      }
      v165 = v186[6];
      if ( v165 )
        goto LABEL_422;
LABEL_416:
      v207 = 0;
      if ( !v164 )
        goto LABEL_429;
      v11 = (*(_DWORD *)v164)-- == 1;
      if ( v11 )
        goto LABEL_424;
      goto LABEL_418;
    }
LABEL_457:
    v11 = (*(_DWORD *)v139)-- == 1;
    if ( !v11 )
      goto LABEL_459;
LABEL_458:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v139 + 8) + 48LL))(v139);
LABEL_459:
    v126 = v189;
    if ( (_DWORD)v9 )
      goto LABEL_492;
    v181 = v195;
    if ( v195 )
      ++*v195;
    v182 = v186[9];
    if ( v182 )
    {
      ++*(_DWORD *)v182;
      if ( v181 )
      {
        v183 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v181, v182);
        v11 = (*v181)-- == 1;
        if ( v11 )
          goto LABEL_465;
LABEL_469:
        if ( !v182 )
          goto LABEL_474;
      }
      else
      {
        v183 = 0;
      }
LABEL_472:
      v11 = (*(_DWORD *)v182)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(__int64))(*(_QWORD *)(v182 + 8) + 48LL))(v182);
      goto LABEL_474;
    }
    v183 = 0;
    if ( v181 )
    {
      v11 = (*v181)-- == 1;
      if ( !v11 )
        goto LABEL_469;
LABEL_465:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v181 + 1) + 48LL))(v181);
      if ( v182 )
        goto LABEL_472;
    }
LABEL_474:
    v184 = v201;
    if ( v201 )
    {
      ++*v201;
      if ( v183 )
      {
        v185 = (*(__int64 (__fastcall **)(__int64, _DWORD *))(qword_1800DEEA0 + 376))(v183, v184);
        v11 = (*(_DWORD *)v183)-- == 1;
        if ( v11 )
          goto LABEL_477;
LABEL_481:
        if ( !v184 )
          goto LABEL_324;
      }
      else
      {
        v185 = -1;
      }
LABEL_484:
      v11 = (*v184)-- == 1;
      if ( v11 )
        (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v184 + 1) + 48LL))(v184);
      goto LABEL_324;
    }
    v185 = -1;
    if ( !v183 )
      break;
    v11 = (*(_DWORD *)v183)-- == 1;
    if ( !v11 )
      goto LABEL_481;
LABEL_477:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v183 + 8) + 48LL))(v183);
    if ( v184 )
      goto LABEL_484;
LABEL_324:
    LODWORD(v9) = 1;
    if ( v185 )
      goto LABEL_492;
  }
  LODWORD(v9) = 1;
LABEL_492:
  v11 = (*v189)-- == 1;
  if ( v11 )
    goto LABEL_487;
LABEL_493:
  if ( (_DWORD)v9 )
    goto LABEL_216;
LABEL_494:
  v6 = v196;
  if ( v196 )
    ++*v196;
  LODWORD(v9) = 2;
  if ( !v6 )
    LODWORD(v9) = 1;
  v51 = v195;
  if ( v195 )
  {
LABEL_104:
    v11 = (*v51)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v51 + 1) + 48LL))();
  }
LABEL_106:
  v52 = v196;
  if ( v196 )
  {
    v11 = (*v196)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v52 + 1) + 48LL))();
  }
  v53 = v197;
  if ( v197 )
  {
    v11 = (*v197)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v53 + 1) + 48LL))();
  }
  v54 = v198;
  if ( v198 )
  {
    v11 = (*v198)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v54 + 1) + 48LL))();
  }
  v55 = v199;
  if ( v199 )
  {
    v11 = (*v199)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v55 + 1) + 48LL))();
  }
  v56 = v200;
  if ( v200 )
  {
    v11 = (*v200)-- == 1;
    if ( v11 )
      (*(void (**)(void))(*((_QWORD *)v56 + 1) + 48LL))();
  }
  v57 = v201;
  if ( v201 && (v11 = *v201 == 1, --*v201, v11) )
  {
    (*(void (**)(void))(*((_QWORD *)v57 + 1) + 48LL))();
    v58 = v202;
    if ( v202 )
      goto LABEL_124;
  }
  else
  {
    v58 = v202;
    if ( v202 )
    {
LABEL_124:
      v11 = (*v58)-- == 1;
      if ( v11 )
        (*(void (**)(void))(*((_QWORD *)v58 + 1) + 48LL))();
    }
  }
  if ( (_DWORD)v9 == 1 )
  {
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
  if ( !v6 )
  {
    v6 = *(_DWORD **)(qword_1800DEEA0 + 224);
    if ( v6 )
    {
      ++*v6;
      return v6;
    }
    return 0;
  }
  return v6;
}


// 0x18006cbf0 HexaSortGame_refresh_score_config

void *__fastcall HexaSortGame_refresh_score_config(void *frame, void *args)
{
  _QWORD *v4; // rbp
  unsigned int (__fastcall *v5)(_BYTE *, void *, __int64, _DWORD **); // rax
  void *result; // rax
  _DWORD *v7; // rdi
  __int64 v8; // r15
  __int64 (__fastcall *v9)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v10; // rbx
  __int64 v11; // rsi
  bool v12; // zf
  __int64 v13; // rbx
  __int64 v14; // r14
  __int64 (__fastcall *v15)(__int64, __int64, __int64); // r12
  _DWORD *v16; // rbp
  __int64 v17; // rbx
  __int64 v18; // rsi
  __int64 v19; // rax
  __int64 v20; // rax
  __int64 v21; // rbx
  int v22; // esi
  _QWORD *v23; // rbp
  int v24; // ebx
  _DWORD *v25; // rdi
  __int64 v26; // rsi
  __int64 (__fastcall *v27)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v28; // rbx
  __int64 v29; // r14
  __int64 (__fastcall *v30)(__int64, __int64, __int64); // r12
  _DWORD *v31; // rbp
  __int64 v32; // rbx
  __int64 v33; // r15
  __int64 v34; // rax
  __int64 v35; // rax
  __int64 v36; // rbx
  int v37; // ebp
  _QWORD *v38; // r14
  _DWORD *v39; // rcx
  __int64 (__fastcall *v40)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v41; // rbx
  __int64 v42; // rsi
  __int64 v43; // rdi
  __int64 v44; // rax
  _DWORD *v45; // rdi
  __int64 v46; // r15
  __int64 (__fastcall *v47)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v48; // rsi
  __int64 v49; // rbp
  __int64 v50; // rbx
  __int64 v51; // r14
  __int64 (__fastcall *v52)(__int64, __int64, __int64); // r12
  _DWORD *v53; // rsi
  __int64 v54; // rbx
  __int64 v55; // rbp
  __int64 v56; // rax
  __int64 v57; // rax
  __int64 v58; // rbx
  int v59; // ebp
  _QWORD *v60; // r14
  _DWORD *v61; // rdi
  __int64 v62; // r15
  __int64 (__fastcall *v63)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v64; // rsi
  __int64 v65; // rbp
  __int64 v66; // rbx
  __int64 v67; // r14
  __int64 (__fastcall *v68)(__int64, __int64, __int64); // r12
  _DWORD *v69; // rsi
  __int64 v70; // rbx
  __int64 v71; // rbp
  __int64 v72; // rax
  __int64 v73; // rax
  __int64 v74; // rbx
  int v75; // ebp
  _QWORD *v76; // r14
  _DWORD *v77; // rdi
  __int64 v78; // r15
  __int64 (__fastcall *v79)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD); // r13
  __int64 v80; // rsi
  __int64 v81; // rbp
  __int64 v82; // rbx
  __int64 v83; // r14
  __int64 (__fastcall *v84)(__int64, __int64, __int64); // r12
  _DWORD *v85; // rsi
  __int64 v86; // rbx
  __int64 v87; // rbp
  __int64 v88; // rax
  __int64 v89; // rax
  __int64 v90; // rbx
  int v91; // ebp
  _QWORD *v92; // rsi
  __int64 (__fastcall *v93)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD); // rbp
  _DWORD *v94; // rbx
  __int64 v95; // rsi
  __int64 v96; // rdi
  __int64 v97; // rax
  _QWORD *v98; // [rsp+38h] [rbp-70h]
  _BYTE v99[8]; // [rsp+40h] [rbp-68h] BYREF
  __int64 v100; // [rsp+48h] [rbp-60h]
  _QWORD *v101; // [rsp+58h] [rbp-50h]
  _DWORD *v102; // [rsp+60h] [rbp-48h] BYREF

  (*(void (__fastcall **)(_BYTE *, _QWORD, __int64))(qword_1800DEEA0 + 8))(v99, 0, 40);
  v100 = (*(__int64 (**)(void))(qword_1800DEEA0 + 312))();
  v4 = (_QWORD *)*((_QWORD *)frame + *((_QWORD *)frame + 2) + 2);
  v101 = v4;
  v5 = *(unsigned int (__fastcall **)(_BYTE *, void *, __int64, _DWORD **))(qword_1800DEEA0 + 152);
  if ( args )
    ++*(_DWORD *)args;
  if ( v5(v99, args, 1, &v102) )
    return 0;
  v7 = v102;
  if ( v102 )
    ++*v102;
  v8 = v4[6];
  if ( v8 )
    ++*(_DWORD *)v8;
  v9 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v10 = v4[3];
  if ( v10 )
  {
    ++*(_DWORD *)v10;
    v11 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v99, v10, 1);
    v12 = (*(_DWORD *)v10)-- == 1;
    if ( !v12 )
    {
      v13 = v4[4];
      v98 = v4;
      if ( v13 )
        goto LABEL_12;
LABEL_17:
      v14 = 0;
      if ( !v11 )
        goto LABEL_21;
      v12 = (*(_DWORD *)v11)-- == 1;
      if ( v12 )
        goto LABEL_14;
LABEL_19:
      if ( !v13 )
        goto LABEL_21;
LABEL_20:
      v12 = (*(_DWORD *)v13)-- == 1;
      if ( !v12 )
        goto LABEL_21;
LABEL_55:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v13 + 8) + 48LL))(v13);
      goto LABEL_21;
    }
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v10 + 8) + 48LL))(v10);
    v13 = v4[4];
    v98 = v4;
    if ( !v13 )
      goto LABEL_17;
  }
  else
  {
    v11 = 0;
    v13 = v4[4];
    v98 = v4;
    if ( !v13 )
      goto LABEL_17;
  }
LABEL_12:
  ++*(_DWORD *)v13;
  if ( !v11 )
  {
    v14 = 0;
    v12 = (*(_DWORD *)v13)-- == 1;
    if ( !v12 )
      goto LABEL_21;
    goto LABEL_55;
  }
  v14 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v11, v13);
  v12 = (*(_DWORD *)v11)-- == 1;
  if ( !v12 )
    goto LABEL_19;
LABEL_14:
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v11 + 8) + 48LL))(v11);
  if ( v13 )
    goto LABEL_20;
LABEL_21:
  v15 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v16 = v102;
  if ( v102 )
    ++*v102;
  v17 = v98[5];
  if ( v17 )
  {
    ++*(_DWORD *)v17;
    if ( !v16 )
    {
      v18 = 0;
      v12 = (*(_DWORD *)v17)-- == 1;
      if ( !v12 )
        goto LABEL_32;
      goto LABEL_57;
    }
    v18 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v16, v17);
    v12 = (*v16)-- == 1;
    if ( v12 )
      goto LABEL_26;
  }
  else
  {
    v18 = 0;
    if ( !v16 )
      goto LABEL_32;
    v12 = (*v16)-- == 1;
    if ( v12 )
    {
LABEL_26:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v16 + 1) + 48LL))(v16);
      if ( !v17 )
        goto LABEL_32;
LABEL_31:
      v12 = (*(_DWORD *)v17)-- == 1;
      if ( !v12 )
        goto LABEL_32;
LABEL_57:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v17 + 8) + 48LL))(v17);
      goto LABEL_32;
    }
  }
  if ( v17 )
    goto LABEL_31;
LABEL_32:
  v19 = v15(1, 1, v18);
  v20 = v9(0, v14, 1, 0, v19, 0);
  v21 = v20;
  if ( v7 && v8 && v20 )
  {
    v22 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v7, v8, v20);
    v23 = v98;
    v12 = (*v7)-- == 1;
    if ( v12 )
LABEL_39:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v7 + 1) + 48LL))(v7);
  }
  else
  {
    v22 = -1;
    v23 = v98;
    if ( v7 )
    {
      v12 = (*v7)-- == 1;
      if ( v12 )
        goto LABEL_39;
    }
  }
  if ( v8 && (v12 = *(_DWORD *)v8 == 1, --*(_DWORD *)v8, v12) )
  {
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v8 + 8) + 48LL))(v8);
    if ( !v21 )
    {
LABEL_44:
      v24 = 0;
      if ( v22 )
        goto LABEL_89;
      goto LABEL_45;
    }
  }
  else if ( !v21 )
  {
    goto LABEL_44;
  }
  v12 = (*(_DWORD *)v21)-- == 1;
  if ( !v12 )
    goto LABEL_44;
  (*(void (__fastcall **)(__int64))(*(_QWORD *)(v21 + 8) + 48LL))(v21);
  v24 = 0;
  if ( v22 )
    goto LABEL_89;
LABEL_45:
  v25 = v102;
  if ( v102 )
    ++*v102;
  v26 = v23[8];
  if ( v26 )
    ++*(_DWORD *)v26;
  v27 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v28 = v23[7];
  if ( v28 )
  {
    ++*(_DWORD *)v28;
    v29 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v99, v28, 1);
    v12 = (*(_DWORD *)v28)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v28 + 8) + 48LL))(v28);
  }
  else
  {
    v29 = 0;
  }
  v30 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v31 = v102;
  if ( v102 )
    ++*v102;
  v32 = v98[6];
  if ( v32 )
  {
    ++*(_DWORD *)v32;
    if ( !v31 )
    {
      v33 = 0;
      v12 = (*(_DWORD *)v32)-- == 1;
      if ( !v12 )
        goto LABEL_74;
      goto LABEL_106;
    }
    v33 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v31, v32);
    v12 = (*v31)-- == 1;
    if ( v12 )
      goto LABEL_68;
  }
  else
  {
    v33 = 0;
    if ( !v31 )
      goto LABEL_74;
    v12 = (*v31)-- == 1;
    if ( v12 )
    {
LABEL_68:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v31 + 1) + 48LL))(v31);
      if ( !v32 )
        goto LABEL_74;
LABEL_73:
      v12 = (*(_DWORD *)v32)-- == 1;
      if ( !v12 )
        goto LABEL_74;
LABEL_106:
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v32 + 8) + 48LL))(v32);
      goto LABEL_74;
    }
  }
  if ( v32 )
    goto LABEL_73;
LABEL_74:
  v34 = v30(1, 1, v33);
  v35 = v27(0, v29, 1, 0, v34, 0);
  v36 = v35;
  if ( v25 && v26 && v35 )
  {
    v37 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v25, v26, v35);
    v38 = v98;
    v12 = (*v25)-- == 1;
    if ( v12 )
LABEL_81:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v25 + 1) + 48LL))(v25);
  }
  else
  {
    v37 = -1;
    v38 = v98;
    if ( v25 )
    {
      v12 = (*v25)-- == 1;
      if ( v12 )
        goto LABEL_81;
    }
  }
  if ( v26 )
  {
    v12 = (*(_DWORD *)v26)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v26 + 8) + 48LL))(v26);
  }
  if ( v36 )
  {
    v12 = (*(_DWORD *)v36)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v36 + 8) + 48LL))(v36);
  }
  v24 = 0;
  if ( v37 )
    goto LABEL_89;
  v40 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 48);
  v41 = v102;
  if ( v102 )
    ++*v102;
  v42 = v38[9];
  if ( !v42 )
  {
    v43 = 0;
    if ( !v41 )
      goto LABEL_114;
    v12 = (*v41)-- == 1;
    if ( v12 )
    {
LABEL_103:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v41 + 1) + 48LL))(v41);
      if ( !v42 )
        goto LABEL_114;
      goto LABEL_112;
    }
LABEL_109:
    if ( !v42 )
      goto LABEL_114;
    goto LABEL_112;
  }
  ++*(_DWORD *)v42;
  if ( v41 )
  {
    v43 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v41, v42);
    v12 = (*v41)-- == 1;
    if ( v12 )
      goto LABEL_103;
    goto LABEL_109;
  }
  v43 = 0;
LABEL_112:
  v12 = (*(_DWORD *)v42)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v42 + 8) + 48LL))(v42);
LABEL_114:
  v24 = 0;
  v44 = v40(0, v43, 0, 0, 0, 0);
  if ( !v44 )
    goto LABEL_89;
  v12 = (*(_DWORD *)v44)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v44 + 8) + 48LL))(v44);
  v45 = v102;
  if ( v102 )
    ++*v102;
  v46 = v38[13];
  if ( v46 )
    ++*(_DWORD *)v46;
  v47 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v48 = v38[10];
  if ( v48 )
  {
    ++*(_DWORD *)v48;
    v49 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v99, v48, 1);
    v12 = (*(_DWORD *)v48)-- == 1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v48 + 8) + 48LL))(v48);
      v50 = v38[11];
      if ( !v50 )
        goto LABEL_124;
      goto LABEL_130;
    }
  }
  else
  {
    v49 = 0;
  }
  v50 = v38[11];
  if ( !v50 )
  {
LABEL_124:
    v51 = 0;
    if ( !v49 )
      goto LABEL_137;
    v12 = (*(_DWORD *)v49)-- == 1;
    if ( !v12 )
    {
LABEL_126:
      if ( !v50 )
        goto LABEL_137;
      goto LABEL_135;
    }
LABEL_132:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v49 + 8) + 48LL))(v49);
    if ( !v50 )
      goto LABEL_137;
    goto LABEL_135;
  }
LABEL_130:
  ++*(_DWORD *)v50;
  if ( v49 )
  {
    v51 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v49, v50);
    v12 = (*(_DWORD *)v49)-- == 1;
    if ( !v12 )
      goto LABEL_126;
    goto LABEL_132;
  }
  v51 = 0;
LABEL_135:
  v12 = (*(_DWORD *)v50)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v50 + 8) + 48LL))(v50);
LABEL_137:
  v52 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v53 = v102;
  if ( v102 )
    ++*v102;
  v54 = v98[12];
  if ( !v54 )
  {
    v55 = 0;
    if ( !v53 )
      goto LABEL_151;
    v12 = (*v53)-- == 1;
    if ( v12 )
      goto LABEL_142;
LABEL_146:
    if ( !v54 )
      goto LABEL_151;
    goto LABEL_149;
  }
  ++*(_DWORD *)v54;
  if ( v53 )
  {
    v55 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v53, v54);
    v12 = (*v53)-- == 1;
    if ( v12 )
    {
LABEL_142:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v53 + 1) + 48LL))(v53);
      if ( !v54 )
        goto LABEL_151;
      goto LABEL_149;
    }
    goto LABEL_146;
  }
  v55 = 0;
LABEL_149:
  v12 = (*(_DWORD *)v54)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v54 + 8) + 48LL))(v54);
LABEL_151:
  v56 = v52(1, 1, v55);
  v57 = v47(0, v51, 1, 0, v56, 0);
  v58 = v57;
  if ( v45 && v46 && v57 )
  {
    v59 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v45, v46, v57);
    v60 = v98;
    v12 = (*v45)-- == 1;
    if ( v12 )
LABEL_158:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v45 + 1) + 48LL))(v45);
  }
  else
  {
    v59 = -1;
    v60 = v98;
    if ( v45 )
    {
      v12 = (*v45)-- == 1;
      if ( v12 )
        goto LABEL_158;
    }
  }
  if ( v46 )
  {
    v12 = (*(_DWORD *)v46)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v46 + 8) + 48LL))(v46);
  }
  if ( v58 )
  {
    v12 = (*(_DWORD *)v58)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v58 + 8) + 48LL))(v58);
  }
  v24 = 0;
  if ( v59 )
    goto LABEL_89;
  v61 = v102;
  if ( v102 )
    ++*v102;
  v62 = v60[15];
  if ( v62 )
    ++*(_DWORD *)v62;
  v63 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v64 = v60[10];
  if ( v64 )
  {
    ++*(_DWORD *)v64;
    v65 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v99, v64, 1);
    v12 = (*(_DWORD *)v64)-- == 1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v64 + 8) + 48LL))(v64);
      v66 = v60[11];
      if ( !v66 )
        goto LABEL_173;
      goto LABEL_179;
    }
  }
  else
  {
    v65 = 0;
  }
  v66 = v60[11];
  if ( !v66 )
  {
LABEL_173:
    v67 = 0;
    if ( !v65 )
      goto LABEL_186;
    v12 = (*(_DWORD *)v65)-- == 1;
    if ( !v12 )
    {
LABEL_175:
      if ( !v66 )
        goto LABEL_186;
      goto LABEL_184;
    }
LABEL_181:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v65 + 8) + 48LL))(v65);
    if ( !v66 )
      goto LABEL_186;
    goto LABEL_184;
  }
LABEL_179:
  ++*(_DWORD *)v66;
  if ( v65 )
  {
    v67 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v65, v66);
    v12 = (*(_DWORD *)v65)-- == 1;
    if ( !v12 )
      goto LABEL_175;
    goto LABEL_181;
  }
  v67 = 0;
LABEL_184:
  v12 = (*(_DWORD *)v66)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v66 + 8) + 48LL))(v66);
LABEL_186:
  v68 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v69 = v102;
  if ( v102 )
    ++*v102;
  v70 = v98[14];
  if ( !v70 )
  {
    v71 = 0;
    if ( !v69 )
      goto LABEL_200;
    v12 = (*v69)-- == 1;
    if ( v12 )
      goto LABEL_191;
LABEL_195:
    if ( !v70 )
      goto LABEL_200;
    goto LABEL_198;
  }
  ++*(_DWORD *)v70;
  if ( v69 )
  {
    v71 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v69, v70);
    v12 = (*v69)-- == 1;
    if ( v12 )
    {
LABEL_191:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v69 + 1) + 48LL))(v69);
      if ( !v70 )
        goto LABEL_200;
      goto LABEL_198;
    }
    goto LABEL_195;
  }
  v71 = 0;
LABEL_198:
  v12 = (*(_DWORD *)v70)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v70 + 8) + 48LL))(v70);
LABEL_200:
  v72 = v68(1, 1, v71);
  v73 = v63(0, v67, 1, 0, v72, 0);
  v74 = v73;
  if ( v61 && v62 && v73 )
  {
    v75 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v61, v62, v73);
    v76 = v98;
    v12 = (*v61)-- == 1;
    if ( v12 )
LABEL_207:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v61 + 1) + 48LL))(v61);
  }
  else
  {
    v75 = -1;
    v76 = v98;
    if ( v61 )
    {
      v12 = (*v61)-- == 1;
      if ( v12 )
        goto LABEL_207;
    }
  }
  if ( v62 )
  {
    v12 = (*(_DWORD *)v62)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v62 + 8) + 48LL))(v62);
  }
  if ( v74 )
  {
    v12 = (*(_DWORD *)v74)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v74 + 8) + 48LL))(v74);
  }
  v24 = 0;
  if ( v75 )
    goto LABEL_89;
  v77 = v102;
  if ( v102 )
    ++*v102;
  v78 = v76[17];
  if ( v78 )
    ++*(_DWORD *)v78;
  v79 = *(__int64 (__fastcall **)(_QWORD, __int64, __int64, _QWORD, __int64, _QWORD))(qword_1800DEEA0 + 48);
  v80 = v76[10];
  if ( v80 )
  {
    ++*(_DWORD *)v80;
    v81 = (*(__int64 (__fastcall **)(_BYTE *, __int64, __int64))(qword_1800DEEA0 + 96))(v99, v80, 1);
    v12 = (*(_DWORD *)v80)-- == 1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v80 + 8) + 48LL))(v80);
      v82 = v76[11];
      if ( !v82 )
        goto LABEL_222;
      goto LABEL_228;
    }
  }
  else
  {
    v81 = 0;
  }
  v82 = v76[11];
  if ( !v82 )
  {
LABEL_222:
    v83 = 0;
    if ( !v81 )
      goto LABEL_235;
    v12 = (*(_DWORD *)v81)-- == 1;
    if ( !v12 )
    {
LABEL_224:
      if ( !v82 )
        goto LABEL_235;
      goto LABEL_233;
    }
LABEL_230:
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v81 + 8) + 48LL))(v81);
    if ( !v82 )
      goto LABEL_235;
    goto LABEL_233;
  }
LABEL_228:
  ++*(_DWORD *)v82;
  if ( v81 )
  {
    v83 = (*(__int64 (__fastcall **)(__int64, __int64))(qword_1800DEEA0 + 384))(v81, v82);
    v12 = (*(_DWORD *)v81)-- == 1;
    if ( !v12 )
      goto LABEL_224;
    goto LABEL_230;
  }
  v83 = 0;
LABEL_233:
  v12 = (*(_DWORD *)v82)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v82 + 8) + 48LL))(v82);
LABEL_235:
  v84 = *(__int64 (__fastcall **)(__int64, __int64, __int64))(qword_1800DEEA0 + 40);
  v85 = v102;
  if ( v102 )
    ++*v102;
  v86 = v98[16];
  if ( !v86 )
  {
    v87 = 0;
    if ( !v85 )
      goto LABEL_249;
    v12 = (*v85)-- == 1;
    if ( v12 )
      goto LABEL_240;
LABEL_244:
    if ( !v86 )
      goto LABEL_249;
    goto LABEL_247;
  }
  ++*(_DWORD *)v86;
  if ( v85 )
  {
    v87 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v85, v86);
    v12 = (*v85)-- == 1;
    if ( v12 )
    {
LABEL_240:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v85 + 1) + 48LL))(v85);
      if ( !v86 )
        goto LABEL_249;
      goto LABEL_247;
    }
    goto LABEL_244;
  }
  v87 = 0;
LABEL_247:
  v12 = (*(_DWORD *)v86)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v86 + 8) + 48LL))(v86);
LABEL_249:
  v88 = v84(1, 1, v87);
  v89 = v79(0, v83, 1, 0, v88, 0);
  v90 = v89;
  if ( v77 && v78 && v89 )
  {
    v91 = (*(__int64 (__fastcall **)(_DWORD *, __int64, __int64))(qword_1800DEEA0 + 416))(v77, v78, v89);
    v92 = v98;
    v12 = (*v77)-- == 1;
    if ( v12 )
LABEL_256:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v77 + 1) + 48LL))(v77);
  }
  else
  {
    v91 = -1;
    v92 = v98;
    if ( v77 )
    {
      v12 = (*v77)-- == 1;
      if ( v12 )
        goto LABEL_256;
    }
  }
  if ( v78 )
  {
    v12 = (*(_DWORD *)v78)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v78 + 8) + 48LL))(v78);
  }
  if ( v90 )
  {
    v12 = (*(_DWORD *)v90)-- == 1;
    if ( v12 )
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v90 + 8) + 48LL))(v90);
  }
  v24 = 0;
  if ( v91 )
    goto LABEL_89;
  v93 = *(__int64 (__fastcall **)(_QWORD, __int64, _QWORD, _QWORD, _QWORD, _QWORD))(qword_1800DEEA0 + 48);
  v94 = v102;
  if ( v102 )
    ++*v102;
  v95 = v92[18];
  if ( !v95 )
  {
    v96 = 0;
    if ( !v94 )
      goto LABEL_278;
    v12 = (*v94)-- == 1;
    if ( v12 )
      goto LABEL_269;
LABEL_273:
    if ( !v95 )
      goto LABEL_278;
    goto LABEL_276;
  }
  ++*(_DWORD *)v95;
  if ( v94 )
  {
    v96 = (*(__int64 (__fastcall **)(_DWORD *, __int64))(qword_1800DEEA0 + 384))(v94, v95);
    v12 = (*v94)-- == 1;
    if ( v12 )
    {
LABEL_269:
      (*(void (__fastcall **)(_DWORD *))(*((_QWORD *)v94 + 1) + 48LL))(v94);
      if ( !v95 )
        goto LABEL_278;
      goto LABEL_276;
    }
    goto LABEL_273;
  }
  v96 = 0;
LABEL_276:
  v12 = (*(_DWORD *)v95)-- == 1;
  if ( v12 )
    (*(void (__fastcall **)(__int64))(*(_QWORD *)(v95 + 8) + 48LL))(v95);
LABEL_278:
  v24 = 0;
  v97 = v93(0, v96, 0, 0, 0, 0);
  if ( v97 )
  {
    v12 = (*(_DWORD *)v97)-- == 1;
    v24 = -1;
    if ( v12 )
    {
      (*(void (__fastcall **)(__int64))(*(_QWORD *)(v97 + 8) + 48LL))(v97);
      v39 = v102;
      if ( !v102 )
        goto LABEL_92;
      goto LABEL_90;
    }
  }
LABEL_89:
  v39 = v102;
  if ( !v102 )
    goto LABEL_92;
LABEL_90:
  v12 = (*v39)-- == 1;
  if ( v12 )
    (*(void (**)(void))(*((_QWORD *)v39 + 1) + 48LL))();
LABEL_92:
  if ( !v24 )
  {
    (*(void (__fastcall **)(__int64))(qword_1800DEEA0 + 56))(1);
    return 0;
  }
  if ( (*(__int64 (**)(void))(qword_1800DEEA0 + 296))() )
    (*(void (**)(void))(qword_1800DEEA0 + 288))();
  result = *(void **)(qword_1800DEEA0 + 224);
  if ( !result )
    return 0;
  ++*(_DWORD *)result;
  return result;
}
