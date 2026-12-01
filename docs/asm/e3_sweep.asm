
bin/e3_sweep:     file format elf64-x86-64


Disassembly of section .init:

0000000000001000 <_init>:
    1000:	f3 0f 1e fa          	endbr64
    1004:	48 83 ec 08          	sub    rsp,0x8
    1008:	48 8b 05 b1 3f 00 00 	mov    rax,QWORD PTR [rip+0x3fb1]        # 4fc0 <__gmon_start__>
    100f:	48 85 c0             	test   rax,rax
    1012:	74 02                	je     1016 <_init+0x16>
    1014:	ff d0                	call   rax
    1016:	48 83 c4 08          	add    rsp,0x8
    101a:	c3                   	ret

Disassembly of section .plt:

0000000000001020 <getenv@plt-0x10>:
    1020:	ff 35 ca 3f 00 00    	push   QWORD PTR [rip+0x3fca]        # 4ff0 <_GLOBAL_OFFSET_TABLE_+0x8>
    1026:	ff 25 cc 3f 00 00    	jmp    QWORD PTR [rip+0x3fcc]        # 4ff8 <_GLOBAL_OFFSET_TABLE_+0x10>
    102c:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]

0000000000001030 <getenv@plt>:
    1030:	ff 25 ca 3f 00 00    	jmp    QWORD PTR [rip+0x3fca]        # 5000 <getenv@GLIBC_2.2.5>
    1036:	68 00 00 00 00       	push   0x0
    103b:	e9 e0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001040 <free@plt>:
    1040:	ff 25 c2 3f 00 00    	jmp    QWORD PTR [rip+0x3fc2]        # 5008 <free@GLIBC_2.2.5>
    1046:	68 01 00 00 00       	push   0x1
    104b:	e9 d0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001050 <strcasecmp@plt>:
    1050:	ff 25 ba 3f 00 00    	jmp    QWORD PTR [rip+0x3fba]        # 5010 <strcasecmp@GLIBC_2.2.5>
    1056:	68 02 00 00 00       	push   0x2
    105b:	e9 c0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001060 <__errno_location@plt>:
    1060:	ff 25 b2 3f 00 00    	jmp    QWORD PTR [rip+0x3fb2]        # 5018 <__errno_location@GLIBC_2.2.5>
    1066:	68 03 00 00 00       	push   0x3
    106b:	e9 b0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001070 <strncmp@plt>:
    1070:	ff 25 aa 3f 00 00    	jmp    QWORD PTR [rip+0x3faa]        # 5020 <strncmp@GLIBC_2.2.5>
    1076:	68 04 00 00 00       	push   0x4
    107b:	e9 a0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001080 <__isoc23_strtoull@plt>:
    1080:	ff 25 a2 3f 00 00    	jmp    QWORD PTR [rip+0x3fa2]        # 5028 <__isoc23_strtoull@GLIBC_2.38>
    1086:	68 05 00 00 00       	push   0x5
    108b:	e9 90 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001090 <fclose@plt>:
    1090:	ff 25 9a 3f 00 00    	jmp    QWORD PTR [rip+0x3f9a]        # 5030 <fclose@GLIBC_2.2.5>
    1096:	68 06 00 00 00       	push   0x6
    109b:	e9 80 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010a0 <strlen@plt>:
    10a0:	ff 25 92 3f 00 00    	jmp    QWORD PTR [rip+0x3f92]        # 5038 <strlen@GLIBC_2.2.5>
    10a6:	68 07 00 00 00       	push   0x7
    10ab:	e9 70 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010b0 <__stack_chk_fail@plt>:
    10b0:	ff 25 8a 3f 00 00    	jmp    QWORD PTR [rip+0x3f8a]        # 5040 <__stack_chk_fail@GLIBC_2.4>
    10b6:	68 08 00 00 00       	push   0x8
    10bb:	e9 60 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010c0 <snprintf@plt>:
    10c0:	ff 25 82 3f 00 00    	jmp    QWORD PTR [rip+0x3f82]        # 5048 <snprintf@GLIBC_2.2.5>
    10c6:	68 09 00 00 00       	push   0x9
    10cb:	e9 50 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010d0 <uname@plt>:
    10d0:	ff 25 7a 3f 00 00    	jmp    QWORD PTR [rip+0x3f7a]        # 5050 <uname@GLIBC_2.2.5>
    10d6:	68 0a 00 00 00       	push   0xa
    10db:	e9 40 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010e0 <gmtime_r@plt>:
    10e0:	ff 25 72 3f 00 00    	jmp    QWORD PTR [rip+0x3f72]        # 5058 <gmtime_r@GLIBC_2.2.5>
    10e6:	68 0b 00 00 00       	push   0xb
    10eb:	e9 30 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010f0 <memset@plt>:
    10f0:	ff 25 6a 3f 00 00    	jmp    QWORD PTR [rip+0x3f6a]        # 5060 <memset@GLIBC_2.2.5>
    10f6:	68 0c 00 00 00       	push   0xc
    10fb:	e9 20 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001100 <fputc@plt>:
    1100:	ff 25 62 3f 00 00    	jmp    QWORD PTR [rip+0x3f62]        # 5068 <fputc@GLIBC_2.2.5>
    1106:	68 0d 00 00 00       	push   0xd
    110b:	e9 10 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001110 <strtok_r@plt>:
    1110:	ff 25 5a 3f 00 00    	jmp    QWORD PTR [rip+0x3f5a]        # 5070 <strtok_r@GLIBC_2.2.5>
    1116:	68 0e 00 00 00       	push   0xe
    111b:	e9 00 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001120 <fgets@plt>:
    1120:	ff 25 52 3f 00 00    	jmp    QWORD PTR [rip+0x3f52]        # 5078 <fgets@GLIBC_2.2.5>
    1126:	68 0f 00 00 00       	push   0xf
    112b:	e9 f0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001130 <strcmp@plt>:
    1130:	ff 25 4a 3f 00 00    	jmp    QWORD PTR [rip+0x3f4a]        # 5080 <strcmp@GLIBC_2.2.5>
    1136:	68 10 00 00 00       	push   0x10
    113b:	e9 e0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001140 <fprintf@plt>:
    1140:	ff 25 42 3f 00 00    	jmp    QWORD PTR [rip+0x3f42]        # 5088 <fprintf@GLIBC_2.2.5>
    1146:	68 11 00 00 00       	push   0x11
    114b:	e9 d0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001150 <time@plt>:
    1150:	ff 25 3a 3f 00 00    	jmp    QWORD PTR [rip+0x3f3a]        # 5090 <time@GLIBC_2.2.5>
    1156:	68 12 00 00 00       	push   0x12
    115b:	e9 c0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001160 <malloc@plt>:
    1160:	ff 25 32 3f 00 00    	jmp    QWORD PTR [rip+0x3f32]        # 5098 <malloc@GLIBC_2.2.5>
    1166:	68 13 00 00 00       	push   0x13
    116b:	e9 b0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001170 <realloc@plt>:
    1170:	ff 25 2a 3f 00 00    	jmp    QWORD PTR [rip+0x3f2a]        # 50a0 <realloc@GLIBC_2.2.5>
    1176:	68 14 00 00 00       	push   0x14
    117b:	e9 a0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001180 <strftime@plt>:
    1180:	ff 25 22 3f 00 00    	jmp    QWORD PTR [rip+0x3f22]        # 50a8 <strftime@GLIBC_2.2.5>
    1186:	68 15 00 00 00       	push   0x15
    118b:	e9 90 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001190 <fopen@plt>:
    1190:	ff 25 1a 3f 00 00    	jmp    QWORD PTR [rip+0x3f1a]        # 50b0 <fopen@GLIBC_2.2.5>
    1196:	68 16 00 00 00       	push   0x16
    119b:	e9 80 fe ff ff       	jmp    1020 <_init+0x20>

00000000000011a0 <sched_getcpu@plt>:
    11a0:	ff 25 12 3f 00 00    	jmp    QWORD PTR [rip+0x3f12]        # 50b8 <sched_getcpu@GLIBC_2.6>
    11a6:	68 17 00 00 00       	push   0x17
    11ab:	e9 70 fe ff ff       	jmp    1020 <_init+0x20>

00000000000011b0 <fwrite@plt>:
    11b0:	ff 25 0a 3f 00 00    	jmp    QWORD PTR [rip+0x3f0a]        # 50c0 <fwrite@GLIBC_2.2.5>
    11b6:	68 18 00 00 00       	push   0x18
    11bb:	e9 60 fe ff ff       	jmp    1020 <_init+0x20>

00000000000011c0 <posix_memalign@plt>:
    11c0:	ff 25 02 3f 00 00    	jmp    QWORD PTR [rip+0x3f02]        # 50c8 <posix_memalign@GLIBC_2.2.5>
    11c6:	68 19 00 00 00       	push   0x19
    11cb:	e9 50 fe ff ff       	jmp    1020 <_init+0x20>

00000000000011d0 <strdup@plt>:
    11d0:	ff 25 fa 3e 00 00    	jmp    QWORD PTR [rip+0x3efa]        # 50d0 <strdup@GLIBC_2.2.5>
    11d6:	68 1a 00 00 00       	push   0x1a
    11db:	e9 40 fe ff ff       	jmp    1020 <_init+0x20>

00000000000011e0 <strerror@plt>:
    11e0:	ff 25 f2 3e 00 00    	jmp    QWORD PTR [rip+0x3ef2]        # 50d8 <strerror@GLIBC_2.2.5>
    11e6:	68 1b 00 00 00       	push   0x1b
    11eb:	e9 30 fe ff ff       	jmp    1020 <_init+0x20>

Disassembly of section .text:

0000000000001200 <main>:
    1200:	48 81 ec f8 05 00 00 	sub    rsp,0x5f8
    1207:	4c 89 ac 24 e0 05 00 	mov    QWORD PTR [rsp+0x5e0],r13
    120e:	00
    120f:	41 89 fd             	mov    r13d,edi
    1212:	48 8d 3d 2e 1e 00 00 	lea    rdi,[rip+0x1e2e]        # 3047 <_IO_stdin_used+0x47>
    1219:	48 89 ac 24 d0 05 00 	mov    QWORD PTR [rsp+0x5d0],rbp
    1220:	00
    1221:	4c 89 b4 24 e8 05 00 	mov    QWORD PTR [rsp+0x5e8],r14
    1228:	00
    1229:	4c 89 bc 24 f0 05 00 	mov    QWORD PTR [rsp+0x5f0],r15
    1230:	00
    1231:	64 48 8b 2c 25 28 00 	mov    rbp,QWORD PTR fs:0x28
    1238:	00 00
    123a:	48 89 ac 24 b8 05 00 	mov    QWORD PTR [rsp+0x5b8],rbp
    1241:	00
    1242:	48 89 f5             	mov    rbp,rsi
    1245:	e8 e6 fd ff ff       	call   1030 <getenv@plt>
    124a:	48 c7 84 24 10 01 00 	mov    QWORD PTR [rsp+0x110],0x30d40
    1251:	00 40 0d 03 00
    1256:	48 89 44 24 40       	mov    QWORD PTR [rsp+0x40],rax
    125b:	48 c7 84 24 18 01 00 	mov    QWORD PTR [rsp+0x118],0xf
    1262:	00 0f 00 00 00
    1267:	48 c7 84 24 20 01 00 	mov    QWORD PTR [rsp+0x120],0x3
    126e:	00 03 00 00 00
    1273:	48 c7 84 24 28 01 00 	mov    QWORD PTR [rsp+0x128],0x1352904
    127a:	00 04 29 35 01
    127f:	48 c7 84 24 30 01 00 	mov    QWORD PTR [rsp+0x130],0x100
    1286:	00 00 01 00 00
    128b:	41 83 fd 01          	cmp    r13d,0x1
    128f:	0f 8e ed 14 00 00    	jle    2782 <main+0x1582>
    1295:	41 8d 45 fe          	lea    eax,[r13-0x2]
    1299:	48 8d 3d 72 1d 00 00 	lea    rdi,[rip+0x1d72]        # 3012 <_IO_stdin_used+0x12>
    12a0:	48 89 9c 24 c8 05 00 	mov    QWORD PTR [rsp+0x5c8],rbx
    12a7:	00
    12a8:	bb 02 00 00 00       	mov    ebx,0x2
    12ad:	83 e0 fe             	and    eax,0xfffffffe
    12b0:	48 89 7c 24 20       	mov    QWORD PTR [rsp+0x20],rdi
    12b5:	4c 8d 7d 08          	lea    r15,[rbp+0x8]
    12b9:	4c 8d 35 a8 1e 00 00 	lea    r14,[rip+0x1ea8]        # 3168 <_IO_stdin_used+0x168>
    12c0:	83 c0 04             	add    eax,0x4
    12c3:	4c 89 a4 24 d8 05 00 	mov    QWORD PTR [rsp+0x5d8],r12
    12ca:	00
    12cb:	89 44 24 28          	mov    DWORD PTR [rsp+0x28],eax
    12cf:	48 8d 05 2e 1d 00 00 	lea    rax,[rip+0x1d2e]        # 3004 <_IO_stdin_used+0x4>
    12d6:	48 89 44 24 18       	mov    QWORD PTR [rsp+0x18],rax
    12db:	48 c7 44 24 10 00 00 	mov    QWORD PTR [rsp+0x10],0x0
    12e2:	00 00
    12e4:	48 c7 44 24 08 00 00 	mov    QWORD PTR [rsp+0x8],0x0
    12eb:	00 00
    12ed:	eb 1e                	jmp    130d <main+0x10d>
    12ef:	44 39 eb             	cmp    ebx,r13d
    12f2:	7d 46                	jge    133a <main+0x13a>
    12f4:	89 d8                	mov    eax,ebx
    12f6:	48 8b 44 c5 00       	mov    rax,QWORD PTR [rbp+rax*8+0x0]
    12fb:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    1300:	49 83 c7 10          	add    r15,0x10
    1304:	83 c3 02             	add    ebx,0x2
    1307:	3b 5c 24 28          	cmp    ebx,DWORD PTR [rsp+0x28]
    130b:	74 66                	je     1373 <main+0x173>
    130d:	4d 8b 27             	mov    r12,QWORD PTR [r15]
    1310:	48 8d 35 3b 1d 00 00 	lea    rsi,[rip+0x1d3b]        # 3052 <_IO_stdin_used+0x52>
    1317:	4c 89 e7             	mov    rdi,r12
    131a:	e8 11 fe ff ff       	call   1130 <strcmp@plt>
    131f:	85 c0                	test   eax,eax
    1321:	0f 84 40 05 00 00    	je     1867 <main+0x667>
    1327:	48 8d 35 2b 1d 00 00 	lea    rsi,[rip+0x1d2b]        # 3059 <_IO_stdin_used+0x59>
    132e:	4c 89 e7             	mov    rdi,r12
    1331:	e8 fa fd ff ff       	call   1130 <strcmp@plt>
    1336:	85 c0                	test   eax,eax
    1338:	74 b5                	je     12ef <main+0xef>
    133a:	48 8d 35 25 1d 00 00 	lea    rsi,[rip+0x1d25]        # 3066 <_IO_stdin_used+0x66>
    1341:	4c 89 e7             	mov    rdi,r12
    1344:	e8 e7 fd ff ff       	call   1130 <strcmp@plt>
    1349:	85 c0                	test   eax,eax
    134b:	0f 85 ff 01 00 00    	jne    1550 <main+0x350>
    1351:	44 39 eb             	cmp    ebx,r13d
    1354:	0f 8d f6 01 00 00    	jge    1550 <main+0x350>
    135a:	89 d8                	mov    eax,ebx
    135c:	49 83 c7 10          	add    r15,0x10
    1360:	83 c3 02             	add    ebx,0x2
    1363:	48 8b 44 c5 00       	mov    rax,QWORD PTR [rbp+rax*8+0x0]
    1368:	48 89 44 24 40       	mov    QWORD PTR [rsp+0x40],rax
    136d:	3b 5c 24 28          	cmp    ebx,DWORD PTR [rsp+0x28]
    1371:	75 9a                	jne    130d <main+0x10d>
    1373:	4c 8b bc 24 10 01 00 	mov    r15,QWORD PTR [rsp+0x110]
    137a:	00
    137b:	48 8b 7c 24 20       	mov    rdi,QWORD PTR [rsp+0x20]
    1380:	48 ba fe ff ff ff ff 	movabs rdx,0x1ffffffffffffffe
    1387:	ff ff 1f
    138a:	49 8d 47 ff          	lea    rax,[r15-0x1]
    138e:	48 39 c2             	cmp    rdx,rax
    1391:	0f 82 e1 06 00 00    	jb     1a78 <main+0x878>
    1397:	48 8b 84 24 18 01 00 	mov    rax,QWORD PTR [rsp+0x118]
    139e:	00
    139f:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    13a6:	00
    13a7:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    13ae:	00
    13af:	48 89 84 24 90 00 00 	mov    QWORD PTR [rsp+0x90],rax
    13b6:	00
    13b7:	48 83 e8 01          	sub    rax,0x1
    13bb:	48 3d fe ff ff 7f    	cmp    rax,0x7ffffffe
    13c1:	0f 87 8f 06 00 00    	ja     1a56 <main+0x856>
    13c7:	48 8b 84 24 20 01 00 	mov    rax,QWORD PTR [rsp+0x120]
    13ce:	00
    13cf:	48 89 84 24 d0 00 00 	mov    QWORD PTR [rsp+0xd0],rax
    13d6:	00
    13d7:	48 83 e8 01          	sub    rax,0x1
    13db:	48 3d fe ff ff 7f    	cmp    rax,0x7ffffffe
    13e1:	0f 87 6f 06 00 00    	ja     1a56 <main+0x856>
    13e7:	48 83 bc 24 30 01 00 	cmp    QWORD PTR [rsp+0x130],0x0
    13ee:	00 00
    13f0:	0f 84 b4 06 00 00    	je     1aaa <main+0x8aa>
    13f6:	e8 d5 fd ff ff       	call   11d0 <strdup@plt>
    13fb:	49 89 c5             	mov    r13,rax
    13fe:	48 85 c0             	test   rax,rax
    1401:	0f 84 1c 01 00 00    	je     1523 <main+0x323>
    1407:	45 31 db             	xor    r11d,r11d
    140a:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    1411:	00
    1412:	48 8d 35 33 1d 00 00 	lea    rsi,[rip+0x1d33]        # 314c <_IO_stdin_used+0x14c>
    1419:	48 89 c7             	mov    rdi,rax
    141c:	4c 89 9c 24 38 01 00 	mov    QWORD PTR [rsp+0x138],r11
    1423:	00
    1424:	e8 e7 fc ff ff       	call   1110 <strtok_r@plt>
    1429:	48 85 c0             	test   rax,rax
    142c:	0f 84 36 13 00 00    	je     2768 <main+0x1568>
    1432:	45 31 d2             	xor    r10d,r10d
    1435:	48 89 9c 24 c8 05 00 	mov    QWORD PTR [rsp+0x5c8],rbx
    143c:	00
    143d:	31 ed                	xor    ebp,ebp
    143f:	31 db                	xor    ebx,ebx
    1441:	4c 89 94 24 a0 00 00 	mov    QWORD PTR [rsp+0xa0],r10
    1448:	00
    1449:	48 89 c7             	mov    rdi,rax
    144c:	eb 4a                	jmp    1498 <main+0x298>
    144e:	48 8d 45 01          	lea    rax,[rbp+0x1]
    1452:	31 ff                	xor    edi,edi
    1454:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    145b:	00
    145c:	48 89 84 24 b8 00 00 	mov    QWORD PTR [rsp+0xb8],rax
    1463:	00
    1464:	48 8b 84 24 a0 00 00 	mov    rax,QWORD PTR [rsp+0xa0]
    146b:	00
    146c:	48 8d 35 d9 1c 00 00 	lea    rsi,[rip+0x1cd9]        # 314c <_IO_stdin_used+0x14c>
    1473:	4c 89 24 e8          	mov    QWORD PTR [rax+rbp*8],r12
    1477:	e8 94 fc ff ff       	call   1110 <strtok_r@plt>
    147c:	48 89 c7             	mov    rdi,rax
    147f:	48 85 c0             	test   rax,rax
    1482:	0f 84 45 04 00 00    	je     18cd <main+0x6cd>
    1488:	48 8b ac 24 b8 00 00 	mov    rbp,QWORD PTR [rsp+0xb8]
    148f:	00
    1490:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1497:	00
    1498:	48 8d b4 24 40 01 00 	lea    rsi,[rsp+0x140]
    149f:	00
    14a0:	48 c7 84 24 40 01 00 	mov    QWORD PTR [rsp+0x140],0x0
    14a7:	00 00 00 00 00
    14ac:	e8 1f 18 00 00       	call   2cd0 <parse_ull>
    14b1:	85 c0                	test   eax,eax
    14b3:	75 5e                	jne    1513 <main+0x313>
    14b5:	4c 89 a4 24 d8 05 00 	mov    QWORD PTR [rsp+0x5d8],r12
    14bc:	00
    14bd:	4c 8b a4 24 40 01 00 	mov    r12,QWORD PTR [rsp+0x140]
    14c4:	00
    14c5:	49 81 fc 40 42 0f 00 	cmp    r12,0xf4240
    14cc:	77 3d                	ja     150b <main+0x30b>
    14ce:	48 39 dd             	cmp    rbp,rbx
    14d1:	0f 85 77 ff ff ff    	jne    144e <main+0x24e>
    14d7:	48 85 ed             	test   rbp,rbp
    14da:	0f 84 6c 05 00 00    	je     1a4c <main+0x84c>
    14e0:	48 8d 5c 2d 00       	lea    rbx,[rbp+rbp*1+0x0]
    14e5:	48 8b bc 24 a0 00 00 	mov    rdi,QWORD PTR [rsp+0xa0]
    14ec:	00
    14ed:	48 8d 34 dd 00 00 00 	lea    rsi,[rbx*8+0x0]
    14f4:	00
    14f5:	e8 76 fc ff ff       	call   1170 <realloc@plt>
    14fa:	48 89 84 24 a0 00 00 	mov    QWORD PTR [rsp+0xa0],rax
    1501:	00
    1502:	48 85 c0             	test   rax,rax
    1505:	0f 85 43 ff ff ff    	jne    144e <main+0x24e>
    150b:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1512:	00
    1513:	4c 89 ef             	mov    rdi,r13
    1516:	e8 25 fb ff ff       	call   1040 <free@plt>
    151b:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    1522:	00
    1523:	48 8b 0d f6 3b 00 00 	mov    rcx,QWORD PTR [rip+0x3bf6]        # 5120 <stderr@GLIBC_2.2.5>
    152a:	ba 2b 00 00 00       	mov    edx,0x2b
    152f:	be 01 00 00 00       	mov    esi,0x1
    1534:	48 8d 3d f5 20 00 00 	lea    rdi,[rip+0x20f5]        # 3630 <_IO_stdin_used+0x630>
    153b:	e8 70 fc ff ff       	call   11b0 <fwrite@plt>
    1540:	c7 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],0x2
    1547:	02 00 00 00
    154b:	e9 37 03 00 00       	jmp    1887 <main+0x687>
    1550:	48 8d 35 1c 1b 00 00 	lea    rsi,[rip+0x1b1c]        # 3073 <_IO_stdin_used+0x73>
    1557:	4c 89 e7             	mov    rdi,r12
    155a:	e8 d1 fb ff ff       	call   1130 <strcmp@plt>
    155f:	85 c0                	test   eax,eax
    1561:	75 16                	jne    1579 <main+0x379>
    1563:	44 39 eb             	cmp    ebx,r13d
    1566:	7d 11                	jge    1579 <main+0x379>
    1568:	89 d8                	mov    eax,ebx
    156a:	48 8b 44 c5 00       	mov    rax,QWORD PTR [rbp+rax*8+0x0]
    156f:	48 89 44 24 20       	mov    QWORD PTR [rsp+0x20],rax
    1574:	e9 87 fd ff ff       	jmp    1300 <main+0x100>
    1579:	48 8d 35 fa 1a 00 00 	lea    rsi,[rip+0x1afa]        # 307a <_IO_stdin_used+0x7a>
    1580:	4c 89 e7             	mov    rdi,r12
    1583:	e8 a8 fb ff ff       	call   1130 <strcmp@plt>
    1588:	85 c0                	test   eax,eax
    158a:	75 11                	jne    159d <main+0x39d>
    158c:	44 39 eb             	cmp    ebx,r13d
    158f:	7d 0c                	jge    159d <main+0x39d>
    1591:	89 d8                	mov    eax,ebx
    1593:	4c 8b 74 c5 00       	mov    r14,QWORD PTR [rbp+rax*8+0x0]
    1598:	e9 63 fd ff ff       	jmp    1300 <main+0x100>
    159d:	48 8d 35 e7 1a 00 00 	lea    rsi,[rip+0x1ae7]        # 308b <_IO_stdin_used+0x8b>
    15a4:	4c 89 e7             	mov    rdi,r12
    15a7:	e8 84 fb ff ff       	call   1130 <strcmp@plt>
    15ac:	85 c0                	test   eax,eax
    15ae:	75 16                	jne    15c6 <main+0x3c6>
    15b0:	44 39 eb             	cmp    ebx,r13d
    15b3:	7d 11                	jge    15c6 <main+0x3c6>
    15b5:	89 d8                	mov    eax,ebx
    15b7:	48 8b 44 c5 00       	mov    rax,QWORD PTR [rbp+rax*8+0x0]
    15bc:	48 89 44 24 18       	mov    QWORD PTR [rsp+0x18],rax
    15c1:	e9 3a fd ff ff       	jmp    1300 <main+0x100>
    15c6:	48 8d 35 cc 1a 00 00 	lea    rsi,[rip+0x1acc]        # 3099 <_IO_stdin_used+0x99>
    15cd:	4c 89 e7             	mov    rdi,r12
    15d0:	e8 5b fb ff ff       	call   1130 <strcmp@plt>
    15d5:	85 c0                	test   eax,eax
    15d7:	75 09                	jne    15e2 <main+0x3e2>
    15d9:	44 39 eb             	cmp    ebx,r13d
    15dc:	0f 8c ae 00 00 00    	jl     1690 <main+0x490>
    15e2:	48 8d 35 bd 1a 00 00 	lea    rsi,[rip+0x1abd]        # 30a6 <_IO_stdin_used+0xa6>
    15e9:	4c 89 e7             	mov    rdi,r12
    15ec:	e8 3f fb ff ff       	call   1130 <strcmp@plt>
    15f1:	85 c0                	test   eax,eax
    15f3:	75 09                	jne    15fe <main+0x3fe>
    15f5:	44 39 eb             	cmp    ebx,r13d
    15f8:	0f 8c e0 00 00 00    	jl     16de <main+0x4de>
    15fe:	48 8d 35 aa 1a 00 00 	lea    rsi,[rip+0x1aaa]        # 30af <_IO_stdin_used+0xaf>
    1605:	4c 89 e7             	mov    rdi,r12
    1608:	e8 23 fb ff ff       	call   1130 <strcmp@plt>
    160d:	85 c0                	test   eax,eax
    160f:	75 09                	jne    161a <main+0x41a>
    1611:	44 39 eb             	cmp    ebx,r13d
    1614:	0f 8c ff 01 00 00    	jl     1819 <main+0x619>
    161a:	48 8d 35 95 1a 00 00 	lea    rsi,[rip+0x1a95]        # 30b6 <_IO_stdin_used+0xb6>
    1621:	4c 89 e7             	mov    rdi,r12
    1624:	e8 07 fb ff ff       	call   1130 <strcmp@plt>
    1629:	85 c0                	test   eax,eax
    162b:	0f 85 ff 00 00 00    	jne    1730 <main+0x530>
    1631:	44 39 eb             	cmp    ebx,r13d
    1634:	0f 8c 91 01 00 00    	jl     17cb <main+0x5cb>
    163a:	48 8d 35 7c 1a 00 00 	lea    rsi,[rip+0x1a7c]        # 30bd <_IO_stdin_used+0xbd>
    1641:	4c 89 e7             	mov    rdi,r12
    1644:	e8 e7 fa ff ff       	call   1130 <strcmp@plt>
    1649:	85 c0                	test   eax,eax
    164b:	0f 85 f2 00 00 00    	jne    1743 <main+0x543>
    1651:	48 8b 3d c8 3a 00 00 	mov    rdi,QWORD PTR [rip+0x3ac8]        # 5120 <stderr@GLIBC_2.2.5>
    1658:	4c 89 e2             	mov    rdx,r12
    165b:	48 8d 35 36 1f 00 00 	lea    rsi,[rip+0x1f36]        # 3598 <_IO_stdin_used+0x598>
    1662:	31 c0                	xor    eax,eax
    1664:	e8 d7 fa ff ff       	call   1140 <fprintf@plt>
    1669:	48 8b 7d 00          	mov    rdi,QWORD PTR [rbp+0x0]
    166d:	e8 7e 15 00 00       	call   2bf0 <usage>
    1672:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    1679:	00
    167a:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1681:	00
    1682:	e9 b9 fe ff ff       	jmp    1540 <main+0x340>
    1687:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    168e:	00 00
    1690:	89 d8                	mov    eax,ebx
    1692:	48 8d b4 24 10 01 00 	lea    rsi,[rsp+0x110]
    1699:	00
    169a:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    169f:	e8 2c 16 00 00       	call   2cd0 <parse_ull>
    16a4:	85 c0                	test   eax,eax
    16a6:	0f 84 54 fc ff ff    	je     1300 <main+0x100>
    16ac:	48 8b 0d 6d 3a 00 00 	mov    rcx,QWORD PTR [rip+0x3a6d]        # 5120 <stderr@GLIBC_2.2.5>
    16b3:	ba 2d 00 00 00       	mov    edx,0x2d
    16b8:	be 01 00 00 00       	mov    esi,0x1
    16bd:	48 8d 3d f4 1d 00 00 	lea    rdi,[rip+0x1df4]        # 34b8 <_IO_stdin_used+0x4b8>
    16c4:	e8 e7 fa ff ff       	call   11b0 <fwrite@plt>
    16c9:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    16d0:	00
    16d1:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    16d8:	00
    16d9:	e9 62 fe ff ff       	jmp    1540 <main+0x340>
    16de:	89 d8                	mov    eax,ebx
    16e0:	48 8d b4 24 18 01 00 	lea    rsi,[rsp+0x118]
    16e7:	00
    16e8:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    16ed:	e8 de 15 00 00       	call   2cd0 <parse_ull>
    16f2:	85 c0                	test   eax,eax
    16f4:	0f 84 06 fc ff ff    	je     1300 <main+0x100>
    16fa:	48 8b 0d 1f 3a 00 00 	mov    rcx,QWORD PTR [rip+0x3a1f]        # 5120 <stderr@GLIBC_2.2.5>
    1701:	ba 29 00 00 00       	mov    edx,0x29
    1706:	be 01 00 00 00       	mov    esi,0x1
    170b:	48 8d 3d d6 1d 00 00 	lea    rdi,[rip+0x1dd6]        # 34e8 <_IO_stdin_used+0x4e8>
    1712:	e8 99 fa ff ff       	call   11b0 <fwrite@plt>
    1717:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    171e:	00
    171f:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1726:	00
    1727:	e9 14 fe ff ff       	jmp    1540 <main+0x340>
    172c:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1730:	48 8d 35 86 19 00 00 	lea    rsi,[rip+0x1986]        # 30bd <_IO_stdin_used+0xbd>
    1737:	4c 89 e7             	mov    rdi,r12
    173a:	e8 f1 f9 ff ff       	call   1130 <strcmp@plt>
    173f:	85 c0                	test   eax,eax
    1741:	74 31                	je     1774 <main+0x574>
    1743:	48 8d 35 7c 19 00 00 	lea    rsi,[rip+0x197c]        # 30c6 <_IO_stdin_used+0xc6>
    174a:	4c 89 e7             	mov    rdi,r12
    174d:	e8 de f9 ff ff       	call   1130 <strcmp@plt>
    1752:	85 c0                	test   eax,eax
    1754:	0f 85 f7 fe ff ff    	jne    1651 <main+0x451>
    175a:	44 39 eb             	cmp    ebx,r13d
    175d:	0f 8d ee fe ff ff    	jge    1651 <main+0x451>
    1763:	89 d8                	mov    eax,ebx
    1765:	48 8b 44 c5 00       	mov    rax,QWORD PTR [rbp+rax*8+0x0]
    176a:	48 89 44 24 10       	mov    QWORD PTR [rsp+0x10],rax
    176f:	e9 8c fb ff ff       	jmp    1300 <main+0x100>
    1774:	44 39 eb             	cmp    ebx,r13d
    1777:	0f 8d d4 fe ff ff    	jge    1651 <main+0x451>
    177d:	89 d8                	mov    eax,ebx
    177f:	48 8d b4 24 30 01 00 	lea    rsi,[rsp+0x130]
    1786:	00
    1787:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    178c:	e8 3f 15 00 00       	call   2cd0 <parse_ull>
    1791:	85 c0                	test   eax,eax
    1793:	0f 84 67 fb ff ff    	je     1300 <main+0x100>
    1799:	48 8b 0d 80 39 00 00 	mov    rcx,QWORD PTR [rip+0x3980]        # 5120 <stderr@GLIBC_2.2.5>
    17a0:	ba 29 00 00 00       	mov    edx,0x29
    17a5:	be 01 00 00 00       	mov    esi,0x1
    17aa:	48 8d 3d b7 1d 00 00 	lea    rdi,[rip+0x1db7]        # 3568 <_IO_stdin_used+0x568>
    17b1:	e8 fa f9 ff ff       	call   11b0 <fwrite@plt>
    17b6:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    17bd:	00
    17be:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    17c5:	00
    17c6:	e9 75 fd ff ff       	jmp    1540 <main+0x340>
    17cb:	89 d8                	mov    eax,ebx
    17cd:	48 8d b4 24 28 01 00 	lea    rsi,[rsp+0x128]
    17d4:	00
    17d5:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    17da:	e8 f1 14 00 00       	call   2cd0 <parse_ull>
    17df:	85 c0                	test   eax,eax
    17e1:	0f 84 19 fb ff ff    	je     1300 <main+0x100>
    17e7:	48 8b 0d 32 39 00 00 	mov    rcx,QWORD PTR [rip+0x3932]        # 5120 <stderr@GLIBC_2.2.5>
    17ee:	ba 27 00 00 00       	mov    edx,0x27
    17f3:	be 01 00 00 00       	mov    esi,0x1
    17f8:	48 8d 3d 41 1d 00 00 	lea    rdi,[rip+0x1d41]        # 3540 <_IO_stdin_used+0x540>
    17ff:	e8 ac f9 ff ff       	call   11b0 <fwrite@plt>
    1804:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    180b:	00
    180c:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1813:	00
    1814:	e9 27 fd ff ff       	jmp    1540 <main+0x340>
    1819:	89 d8                	mov    eax,ebx
    181b:	48 8d b4 24 20 01 00 	lea    rsi,[rsp+0x120]
    1822:	00
    1823:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    1828:	e8 a3 14 00 00       	call   2cd0 <parse_ull>
    182d:	85 c0                	test   eax,eax
    182f:	0f 84 cb fa ff ff    	je     1300 <main+0x100>
    1835:	48 8b 0d e4 38 00 00 	mov    rcx,QWORD PTR [rip+0x38e4]        # 5120 <stderr@GLIBC_2.2.5>
    183c:	ba 27 00 00 00       	mov    edx,0x27
    1841:	be 01 00 00 00       	mov    esi,0x1
    1846:	48 8d 3d cb 1c 00 00 	lea    rdi,[rip+0x1ccb]        # 3518 <_IO_stdin_used+0x518>
    184d:	e8 5e f9 ff ff       	call   11b0 <fwrite@plt>
    1852:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    1859:	00
    185a:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1861:	00
    1862:	e9 d9 fc ff ff       	jmp    1540 <main+0x340>
    1867:	48 8b 7d 00          	mov    rdi,QWORD PTR [rbp+0x0]
    186b:	89 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],eax
    1872:	e8 79 13 00 00       	call   2bf0 <usage>
    1877:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    187e:	00
    187f:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1886:	00
    1887:	48 8b 84 24 b8 05 00 	mov    rax,QWORD PTR [rsp+0x5b8]
    188e:	00
    188f:	64 48 2b 04 25 28 00 	sub    rax,QWORD PTR fs:0x28
    1896:	00 00
    1898:	0f 85 b5 0e 00 00    	jne    2753 <main+0x1553>
    189e:	8b 84 24 b4 00 00 00 	mov    eax,DWORD PTR [rsp+0xb4]
    18a5:	48 8b ac 24 d0 05 00 	mov    rbp,QWORD PTR [rsp+0x5d0]
    18ac:	00
    18ad:	4c 8b ac 24 e0 05 00 	mov    r13,QWORD PTR [rsp+0x5e0]
    18b4:	00
    18b5:	4c 8b b4 24 e8 05 00 	mov    r14,QWORD PTR [rsp+0x5e8]
    18bc:	00
    18bd:	4c 8b bc 24 f0 05 00 	mov    r15,QWORD PTR [rsp+0x5f0]
    18c4:	00
    18c5:	48 81 c4 f8 05 00 00 	add    rsp,0x5f8
    18cc:	c3                   	ret
    18cd:	4c 89 ef             	mov    rdi,r13
    18d0:	49 89 c4             	mov    r12,rax
    18d3:	e8 68 f7 ff ff       	call   1040 <free@plt>
    18d8:	48 83 bc 24 b8 00 00 	cmp    QWORD PTR [rsp+0xb8],0x0
    18df:	00 00
    18e1:	0f 84 57 0e 00 00    	je     273e <main+0x153e>
    18e7:	4c 89 f7             	mov    rdi,r14
    18ea:	e8 e1 f8 ff ff       	call   11d0 <strdup@plt>
    18ef:	49 89 c6             	mov    r14,rax
    18f2:	48 85 c0             	test   rax,rax
    18f5:	0f 84 7e 03 00 00    	je     1c79 <main+0xa79>
    18fb:	45 31 c9             	xor    r9d,r9d
    18fe:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    1905:	00
    1906:	48 8d 35 3f 18 00 00 	lea    rsi,[rip+0x183f]        # 314c <_IO_stdin_used+0x14c>
    190d:	48 89 c7             	mov    rdi,rax
    1910:	4c 89 8c 24 38 01 00 	mov    QWORD PTR [rsp+0x138],r9
    1917:	00
    1918:	e8 f3 f7 ff ff       	call   1110 <strtok_r@plt>
    191d:	48 85 c0             	test   rax,rax
    1920:	0f 84 4f 0e 00 00    	je     2775 <main+0x1575>
    1926:	4c 89 74 24 20       	mov    QWORD PTR [rsp+0x20],r14
    192b:	31 ed                	xor    ebp,ebp
    192d:	45 31 ed             	xor    r13d,r13d
    1930:	31 db                	xor    ebx,ebx
    1932:	49 89 c6             	mov    r14,rax
    1935:	e9 d9 00 00 00       	jmp    1a13 <main+0x813>
    193a:	ba 08 00 00 00       	mov    edx,0x8
    193f:	48 8d 35 8e 17 00 00 	lea    rsi,[rip+0x178e]        # 30d4 <_IO_stdin_used+0xd4>
    1946:	4c 89 f7             	mov    rdi,r14
    1949:	e8 22 f7 ff ff       	call   1070 <strncmp@plt>
    194e:	85 c0                	test   eax,eax
    1950:	0f 85 19 03 00 00    	jne    1c6f <main+0xa6f>
    1956:	49 8d 7e 08          	lea    rdi,[r14+0x8]
    195a:	48 8d b4 24 40 01 00 	lea    rsi,[rsp+0x140]
    1961:	00
    1962:	48 c7 84 24 40 01 00 	mov    QWORD PTR [rsp+0x140],0x0
    1969:	00 00 00 00 00
    196e:	e8 5d 13 00 00       	call   2cd0 <parse_ull>
    1973:	85 c0                	test   eax,eax
    1975:	0f 85 f4 02 00 00    	jne    1c6f <main+0xa6f>
    197b:	4c 8b b4 24 40 01 00 	mov    r14,QWORD PTR [rsp+0x140]
    1982:	00
    1983:	49 8d 46 ff          	lea    rax,[r14-0x1]
    1987:	48 83 f8 63          	cmp    rax,0x63
    198b:	0f 87 de 02 00 00    	ja     1c6f <main+0xa6f>
    1991:	4c 89 f1             	mov    rcx,r14
    1994:	be 20 00 00 00       	mov    esi,0x20
    1999:	31 c0                	xor    eax,eax
    199b:	48 8d 15 3b 17 00 00 	lea    rdx,[rip+0x173b]        # 30dd <_IO_stdin_used+0xdd>
    19a2:	48 8d bc 24 10 03 00 	lea    rdi,[rsp+0x310]
    19a9:	00
    19aa:	e8 11 f7 ff ff       	call   10c0 <snprintf@plt>
    19af:	44 89 b4 24 30 03 00 	mov    DWORD PTR [rsp+0x330],r14d
    19b6:	00
    19b7:	4c 39 eb             	cmp    rbx,r13
    19ba:	0f 84 8e 02 00 00    	je     1c4e <main+0xa4e>
    19c0:	8b 84 24 30 03 00 00 	mov    eax,DWORD PTR [rsp+0x330]
    19c7:	48 8d 35 7e 17 00 00 	lea    rsi,[rip+0x177e]        # 314c <_IO_stdin_used+0x14c>
    19ce:	31 ff                	xor    edi,edi
    19d0:	66 0f 6f 84 24 10 03 	movdqa xmm0,XMMWORD PTR [rsp+0x310]
    19d7:	00 00
    19d9:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    19e0:	00
    19e1:	41 0f 11 04 2c       	movups XMMWORD PTR [r12+rbp*1],xmm0
    19e6:	66 0f 6f 84 24 20 03 	movdqa xmm0,XMMWORD PTR [rsp+0x320]
    19ed:	00 00
    19ef:	41 89 44 2c 20       	mov    DWORD PTR [r12+rbp*1+0x20],eax
    19f4:	41 0f 11 44 2c 10    	movups XMMWORD PTR [r12+rbp*1+0x10],xmm0
    19fa:	48 83 c5 24          	add    rbp,0x24
    19fe:	e8 0d f7 ff ff       	call   1110 <strtok_r@plt>
    1a03:	49 89 c6             	mov    r14,rax
    1a06:	48 85 c0             	test   rax,rax
    1a09:	0f 84 ac 00 00 00    	je     1abb <main+0x8bb>
    1a0f:	48 83 c3 01          	add    rbx,0x1
    1a13:	48 8d 35 b2 16 00 00 	lea    rsi,[rip+0x16b2]        # 30cc <_IO_stdin_used+0xcc>
    1a1a:	4c 89 f7             	mov    rdi,r14
    1a1d:	e8 0e f7 ff ff       	call   1130 <strcmp@plt>
    1a22:	85 c0                	test   eax,eax
    1a24:	0f 85 10 ff ff ff    	jne    193a <main+0x73a>
    1a2a:	48 b8 69 6e 72 61 6e 	movabs rax,0x65676e61726e69
    1a31:	67 65 00
    1a34:	45 31 c0             	xor    r8d,r8d
    1a37:	48 89 84 24 10 03 00 	mov    QWORD PTR [rsp+0x310],rax
    1a3e:	00
    1a3f:	44 89 84 24 30 03 00 	mov    DWORD PTR [rsp+0x330],r8d
    1a46:	00
    1a47:	e9 6b ff ff ff       	jmp    19b7 <main+0x7b7>
    1a4c:	bb 10 00 00 00       	mov    ebx,0x10
    1a51:	e9 8f fa ff ff       	jmp    14e5 <main+0x2e5>
    1a56:	48 8b 0d c3 36 00 00 	mov    rcx,QWORD PTR [rip+0x36c3]        # 5120 <stderr@GLIBC_2.2.5>
    1a5d:	ba 36 00 00 00       	mov    edx,0x36
    1a62:	be 01 00 00 00       	mov    esi,0x1
    1a67:	48 8d 3d 8a 1b 00 00 	lea    rdi,[rip+0x1b8a]        # 35f8 <_IO_stdin_used+0x5f8>
    1a6e:	e8 3d f7 ff ff       	call   11b0 <fwrite@plt>
    1a73:	e9 c8 fa ff ff       	jmp    1540 <main+0x340>
    1a78:	48 8b 0d a1 36 00 00 	mov    rcx,QWORD PTR [rip+0x36a1]        # 5120 <stderr@GLIBC_2.2.5>
    1a7f:	ba 2d 00 00 00       	mov    edx,0x2d
    1a84:	be 01 00 00 00       	mov    esi,0x1
    1a89:	48 8d 3d 38 1b 00 00 	lea    rdi,[rip+0x1b38]        # 35c8 <_IO_stdin_used+0x5c8>
    1a90:	e8 1b f7 ff ff       	call   11b0 <fwrite@plt>
    1a95:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    1a9c:	00
    1a9d:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1aa4:	00
    1aa5:	e9 96 fa ff ff       	jmp    1540 <main+0x340>
    1aaa:	48 c7 84 24 30 01 00 	mov    QWORD PTR [rsp+0x130],0x1
    1ab1:	00 01 00 00 00
    1ab6:	e9 3b f9 ff ff       	jmp    13f6 <main+0x1f6>
    1abb:	48 8b 7c 24 20       	mov    rdi,QWORD PTR [rsp+0x20]
    1ac0:	48 89 84 24 a8 00 00 	mov    QWORD PTR [rsp+0xa8],rax
    1ac7:	00
    1ac8:	e8 73 f5 ff ff       	call   1040 <free@plt>
    1acd:	48 83 fb ff          	cmp    rbx,0xffffffffffffffff
    1ad1:	0f 84 a2 01 00 00    	je     1c79 <main+0xa79>
    1ad7:	48 8b 7c 24 18       	mov    rdi,QWORD PTR [rsp+0x18]
    1adc:	e8 ef f6 ff ff       	call   11d0 <strdup@plt>
    1ae1:	48 89 c5             	mov    rbp,rax
    1ae4:	48 85 c0             	test   rax,rax
    1ae7:	0f 84 70 0a 00 00    	je     255d <main+0x135d>
    1aed:	31 ff                	xor    edi,edi
    1aef:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    1af6:	00
    1af7:	48 8d 35 4e 16 00 00 	lea    rsi,[rip+0x164e]        # 314c <_IO_stdin_used+0x14c>
    1afe:	48 89 bc 24 38 01 00 	mov    QWORD PTR [rsp+0x138],rdi
    1b05:	00
    1b06:	48 89 c7             	mov    rdi,rax
    1b09:	e8 02 f6 ff ff       	call   1110 <strtok_r@plt>
    1b0e:	48 85 c0             	test   rax,rax
    1b11:	0f 84 3e 0a 00 00    	je     2555 <main+0x1355>
    1b17:	48 89 5c 24 30       	mov    QWORD PTR [rsp+0x30],rbx
    1b1c:	45 31 ed             	xor    r13d,r13d
    1b1f:	4c 89 64 24 18       	mov    QWORD PTR [rsp+0x18],r12
    1b24:	49 89 c4             	mov    r12,rax
    1b27:	48 89 6c 24 20       	mov    QWORD PTR [rsp+0x20],rbp
    1b2c:	31 ed                	xor    ebp,ebp
    1b2e:	41 80 3c 24 00       	cmp    BYTE PTR [r12],0x0
    1b33:	0f 84 12 0a 00 00    	je     254b <main+0x134b>
    1b39:	e8 22 f5 ff ff       	call   1060 <__errno_location@plt>
    1b3e:	48 8d b4 24 40 01 00 	lea    rsi,[rsp+0x140]
    1b45:	00
    1b46:	ba 0a 00 00 00       	mov    edx,0xa
    1b4b:	4c 89 e7             	mov    rdi,r12
    1b4e:	c7 00 00 00 00 00    	mov    DWORD PTR [rax],0x0
    1b54:	48 89 c3             	mov    rbx,rax
    1b57:	48 89 44 24 28       	mov    QWORD PTR [rsp+0x28],rax
    1b5c:	48 c7 84 24 40 01 00 	mov    QWORD PTR [rsp+0x140],0x0
    1b63:	00 00 00 00 00
    1b68:	e8 13 f5 ff ff       	call   1080 <__isoc23_strtoull@plt>
    1b6d:	8b 33                	mov    esi,DWORD PTR [rbx]
    1b6f:	49 89 c6             	mov    r14,rax
    1b72:	85 f6                	test   esi,esi
    1b74:	0f 85 d1 09 00 00    	jne    254b <main+0x134b>
    1b7a:	48 8b 9c 24 40 01 00 	mov    rbx,QWORD PTR [rsp+0x140]
    1b81:	00
    1b82:	4c 39 e3             	cmp    rbx,r12
    1b85:	0f 84 c0 09 00 00    	je     254b <main+0x134b>
    1b8b:	80 3b 00             	cmp    BYTE PTR [rbx],0x0
    1b8e:	0f 84 a0 0b 00 00    	je     2734 <main+0x1534>
    1b94:	48 8d 35 5b 15 00 00 	lea    rsi,[rip+0x155b]        # 30f6 <_IO_stdin_used+0xf6>
    1b9b:	48 89 df             	mov    rdi,rbx
    1b9e:	e8 ad f4 ff ff       	call   1050 <strcasecmp@plt>
    1ba3:	85 c0                	test   eax,eax
    1ba5:	0f 84 89 0b 00 00    	je     2734 <main+0x1534>
    1bab:	48 8d 35 c6 14 00 00 	lea    rsi,[rip+0x14c6]        # 3078 <_IO_stdin_used+0x78>
    1bb2:	48 89 df             	mov    rdi,rbx
    1bb5:	e8 96 f4 ff ff       	call   1050 <strcasecmp@plt>
    1bba:	85 c0                	test   eax,eax
    1bbc:	0f 84 68 0b 00 00    	je     272a <main+0x152a>
    1bc2:	48 8d 35 21 15 00 00 	lea    rsi,[rip+0x1521]        # 30ea <_IO_stdin_used+0xea>
    1bc9:	48 89 df             	mov    rdi,rbx
    1bcc:	e8 7f f4 ff ff       	call   1050 <strcasecmp@plt>
    1bd1:	85 c0                	test   eax,eax
    1bd3:	0f 84 51 0b 00 00    	je     272a <main+0x152a>
    1bd9:	48 8d 35 0e 15 00 00 	lea    rsi,[rip+0x150e]        # 30ee <_IO_stdin_used+0xee>
    1be0:	48 89 df             	mov    rdi,rbx
    1be3:	e8 68 f4 ff ff       	call   1050 <strcasecmp@plt>
    1be8:	85 c0                	test   eax,eax
    1bea:	0f 85 10 0d 00 00    	jne    2900 <main+0x1700>
    1bf0:	b9 00 00 10 00       	mov    ecx,0x100000
    1bf5:	4c 89 f0             	mov    rax,r14
    1bf8:	48 f7 e1             	mul    rcx
    1bfb:	0f 80 4a 09 00 00    	jo     254b <main+0x134b>
    1c01:	4c 89 f3             	mov    rbx,r14
    1c04:	48 0f af d9          	imul   rbx,rcx
    1c08:	48 83 fb 3f          	cmp    rbx,0x3f
    1c0c:	0f 86 39 09 00 00    	jbe    254b <main+0x134b>
    1c12:	4c 39 ed             	cmp    rbp,r13
    1c15:	0f 84 fc 08 00 00    	je     2517 <main+0x1317>
    1c1b:	48 8b 84 24 a8 00 00 	mov    rax,QWORD PTR [rsp+0xa8]
    1c22:	00
    1c23:	48 8d 94 24 38 01 00 	lea    rdx,[rsp+0x138]
    1c2a:	00
    1c2b:	48 8d 35 1a 15 00 00 	lea    rsi,[rip+0x151a]        # 314c <_IO_stdin_used+0x14c>
    1c32:	31 ff                	xor    edi,edi
    1c34:	48 89 1c e8          	mov    QWORD PTR [rax+rbp*8],rbx
    1c38:	e8 d3 f4 ff ff       	call   1110 <strtok_r@plt>
    1c3d:	49 89 c4             	mov    r12,rax
    1c40:	48 85 c0             	test   rax,rax
    1c43:	74 7b                	je     1cc0 <main+0xac0>
    1c45:	48 83 c5 01          	add    rbp,0x1
    1c49:	e9 e0 fe ff ff       	jmp    1b2e <main+0x92e>
    1c4e:	48 85 db             	test   rbx,rbx
    1c51:	74 65                	je     1cb8 <main+0xab8>
    1c53:	4c 8d 2c 1b          	lea    r13,[rbx+rbx*1]
    1c57:	49 6b f5 24          	imul   rsi,r13,0x24
    1c5b:	4c 89 e7             	mov    rdi,r12
    1c5e:	e8 0d f5 ff ff       	call   1170 <realloc@plt>
    1c63:	49 89 c4             	mov    r12,rax
    1c66:	48 85 c0             	test   rax,rax
    1c69:	0f 85 51 fd ff ff    	jne    19c0 <main+0x7c0>
    1c6f:	48 8b 7c 24 20       	mov    rdi,QWORD PTR [rsp+0x20]
    1c74:	e8 c7 f3 ff ff       	call   1040 <free@plt>
    1c79:	48 8b 0d a0 34 00 00 	mov    rcx,QWORD PTR [rip+0x34a0]        # 5120 <stderr@GLIBC_2.2.5>
    1c80:	ba 47 00 00 00       	mov    edx,0x47
    1c85:	be 01 00 00 00       	mov    esi,0x1
    1c8a:	48 8d 3d cf 19 00 00 	lea    rdi,[rip+0x19cf]        # 3660 <_IO_stdin_used+0x660>
    1c91:	e8 1a f5 ff ff       	call   11b0 <fwrite@plt>
    1c96:	48 8b bc 24 a0 00 00 	mov    rdi,QWORD PTR [rsp+0xa0]
    1c9d:	00
    1c9e:	e8 9d f3 ff ff       	call   1040 <free@plt>
    1ca3:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    1caa:	00
    1cab:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    1cb2:	00
    1cb3:	e9 88 f8 ff ff       	jmp    1540 <main+0x340>
    1cb8:	41 bd 08 00 00 00    	mov    r13d,0x8
    1cbe:	eb 97                	jmp    1c57 <main+0xa57>
    1cc0:	48 8b 7c 24 20       	mov    rdi,QWORD PTR [rsp+0x20]
    1cc5:	48 89 ac 24 d8 00 00 	mov    QWORD PTR [rsp+0xd8],rbp
    1ccc:	00
    1ccd:	48 8b 5c 24 30       	mov    rbx,QWORD PTR [rsp+0x30]
    1cd2:	4c 8b 64 24 18       	mov    r12,QWORD PTR [rsp+0x18]
    1cd7:	e8 64 f3 ff ff       	call   1040 <free@plt>
    1cdc:	48 83 bc 24 d8 00 00 	cmp    QWORD PTR [rsp+0xd8],0xffffffffffffffff
    1ce3:	00 ff
    1ce5:	0f 84 72 08 00 00    	je     255d <main+0x135d>
    1ceb:	48 8b 44 24 40       	mov    rax,QWORD PTR [rsp+0x40]
    1cf0:	48 85 c0             	test   rax,rax
    1cf3:	0f 84 ab 08 00 00    	je     25a4 <main+0x13a4>
    1cf9:	80 38 00             	cmp    BYTE PTR [rax],0x0
    1cfc:	0f 84 a2 08 00 00    	je     25a4 <main+0x13a4>
    1d02:	31 ff                	xor    edi,edi
    1d04:	e8 47 f4 ff ff       	call   1150 <time@plt>
    1d09:	48 8d b4 24 40 01 00 	lea    rsi,[rsp+0x140]
    1d10:	00
    1d11:	48 8d bc 24 38 01 00 	lea    rdi,[rsp+0x138]
    1d18:	00
    1d19:	48 89 84 24 38 01 00 	mov    QWORD PTR [rsp+0x138],rax
    1d20:	00
    1d21:	e8 ba f3 ff ff       	call   10e0 <gmtime_r@plt>
    1d26:	48 85 c0             	test   rax,rax
    1d29:	0f 84 91 08 00 00    	je     25c0 <main+0x13c0>
    1d2f:	48 8d bc 24 90 05 00 	lea    rdi,[rsp+0x590]
    1d36:	00
    1d37:	48 8d 8c 24 40 01 00 	lea    rcx,[rsp+0x140]
    1d3e:	00
    1d3f:	be 20 00 00 00       	mov    esi,0x20
    1d44:	48 8d 15 ad 13 00 00 	lea    rdx,[rip+0x13ad]        # 30f8 <_IO_stdin_used+0xf8>
    1d4b:	e8 30 f4 ff ff       	call   1180 <strftime@plt>
    1d50:	48 85 c0             	test   rax,rax
    1d53:	0f 84 67 08 00 00    	je     25c0 <main+0x13c0>
    1d59:	e8 42 f4 ff ff       	call   11a0 <sched_getcpu@plt>
    1d5e:	ba 80 02 00 00       	mov    edx,0x280
    1d63:	31 f6                	xor    esi,esi
    1d65:	48 8d bc 24 10 03 00 	lea    rdi,[rsp+0x310]
    1d6c:	00
    1d6d:	89 84 24 b0 00 00 00 	mov    DWORD PTR [rsp+0xb0],eax
    1d74:	e8 77 f3 ff ff       	call   10f0 <memset@plt>
    1d79:	48 8b 44 24 08       	mov    rax,QWORD PTR [rsp+0x8]
    1d7e:	48 85 c0             	test   rax,rax
    1d81:	0f 84 73 09 00 00    	je     26fa <main+0x14fa>
    1d87:	80 38 00             	cmp    BYTE PTR [rax],0x0
    1d8a:	0f 84 6a 09 00 00    	je     26fa <main+0x14fa>
    1d90:	48 8b 4c 24 08       	mov    rcx,QWORD PTR [rsp+0x8]
    1d95:	be 40 00 00 00       	mov    esi,0x40
    1d9a:	31 c0                	xor    eax,eax
    1d9c:	48 8d 15 92 12 00 00 	lea    rdx,[rip+0x1292]        # 3035 <_IO_stdin_used+0x35>
    1da3:	48 8d bc 24 10 03 00 	lea    rdi,[rsp+0x310]
    1daa:	00
    1dab:	e8 10 f3 ff ff       	call   10c0 <snprintf@plt>
    1db0:	48 8d b4 24 50 03 00 	lea    rsi,[rsp+0x350]
    1db7:	00
    1db8:	ba 80 00 00 00       	mov    edx,0x80
    1dbd:	48 8d 3d 52 13 00 00 	lea    rdi,[rip+0x1352]        # 3116 <_IO_stdin_used+0x116>
    1dc4:	e8 c7 0f 00 00       	call   2d90 <read_cpuinfo_field>
    1dc9:	85 c0                	test   eax,eax
    1dcb:	0f 85 18 0b 00 00    	jne    28e9 <main+0x16e9>
    1dd1:	48 8d b4 24 d0 03 00 	lea    rsi,[rsp+0x3d0]
    1dd8:	00
    1dd9:	ba 20 00 00 00       	mov    edx,0x20
    1dde:	48 8d 3d 3c 13 00 00 	lea    rdi,[rip+0x133c]        # 3121 <_IO_stdin_used+0x121>
    1de5:	e8 a6 0f 00 00       	call   2d90 <read_cpuinfo_field>
    1dea:	85 c0                	test   eax,eax
    1dec:	0f 85 e0 0a 00 00    	jne    28d2 <main+0x16d2>
    1df2:	48 8d b4 24 f0 03 00 	lea    rsi,[rsp+0x3f0]
    1df9:	00
    1dfa:	ba 20 00 00 00       	mov    edx,0x20
    1dff:	48 8d 3d 26 13 00 00 	lea    rdi,[rip+0x1326]        # 312c <_IO_stdin_used+0x12c>
    1e06:	e8 85 0f 00 00       	call   2d90 <read_cpuinfo_field>
    1e0b:	85 c0                	test   eax,eax
    1e0d:	0f 85 a8 0a 00 00    	jne    28bb <main+0x16bb>
    1e13:	48 8d b4 24 10 04 00 	lea    rsi,[rsp+0x410]
    1e1a:	00
    1e1b:	ba 20 00 00 00       	mov    edx,0x20
    1e20:	48 8d 3d 0b 13 00 00 	lea    rdi,[rip+0x130b]        # 3132 <_IO_stdin_used+0x132>
    1e27:	e8 64 0f 00 00       	call   2d90 <read_cpuinfo_field>
    1e2c:	85 c0                	test   eax,eax
    1e2e:	0f 85 70 0a 00 00    	jne    28a4 <main+0x16a4>
    1e34:	48 8d b4 24 30 04 00 	lea    rsi,[rsp+0x430]
    1e3b:	00
    1e3c:	ba 20 00 00 00       	mov    edx,0x20
    1e41:	48 8d 3d f3 12 00 00 	lea    rdi,[rip+0x12f3]        # 313b <_IO_stdin_used+0x13b>
    1e48:	e8 43 0f 00 00       	call   2d90 <read_cpuinfo_field>
    1e4d:	85 c0                	test   eax,eax
    1e4f:	0f 85 38 0a 00 00    	jne    288d <main+0x168d>
    1e55:	48 8d bc 24 80 01 00 	lea    rdi,[rsp+0x180]
    1e5c:	00
    1e5d:	e8 6e f2 ff ff       	call   10d0 <uname@plt>
    1e62:	85 c0                	test   eax,eax
    1e64:	0f 85 79 08 00 00    	jne    26e3 <main+0x14e3>
    1e6a:	48 8d 8c 24 02 02 00 	lea    rcx,[rsp+0x202]
    1e71:	00
    1e72:	48 8d bc 24 50 04 00 	lea    rdi,[rsp+0x450]
    1e79:	00
    1e7a:	be 80 00 00 00       	mov    esi,0x80
    1e7f:	48 8d 15 af 11 00 00 	lea    rdx,[rip+0x11af]        # 3035 <_IO_stdin_used+0x35>
    1e86:	e8 35 f2 ff ff       	call   10c0 <snprintf@plt>
    1e8b:	66 0f 6f 05 3d 1a 00 	movdqa xmm0,XMMWORD PTR [rip+0x1a3d]        # 38d0 <_IO_stdin_used+0x8d0>
    1e92:	00
    1e93:	48 8b 44 24 10       	mov    rax,QWORD PTR [rsp+0x10]
    1e98:	b9 16 00 00 00       	mov    ecx,0x16
    1e9d:	48 8d bc 24 10 05 00 	lea    rdi,[rsp+0x510]
    1ea4:	00
    1ea5:	48 8d 35 34 18 00 00 	lea    rsi,[rip+0x1834]        # 36e0 <_IO_stdin_used+0x6e0>
    1eac:	4c 8b 35 4d 32 00 00 	mov    r14,QWORD PTR [rip+0x324d]        # 5100 <stdout@GLIBC_2.2.5>
    1eb3:	0f 29 84 24 d0 04 00 	movaps XMMWORD PTR [rsp+0x4d0],xmm0
    1eba:	00
    1ebb:	f3 a5                	rep movs DWORD PTR [rdi],DWORD PTR [rsi]
    1ebd:	48 85 c0             	test   rax,rax
    1ec0:	74 17                	je     1ed9 <main+0xcd9>
    1ec2:	48 8d 35 7c 12 00 00 	lea    rsi,[rip+0x127c]        # 3145 <_IO_stdin_used+0x145>
    1ec9:	48 89 c7             	mov    rdi,rax
    1ecc:	e8 5f f2 ff ff       	call   1130 <strcmp@plt>
    1ed1:	85 c0                	test   eax,eax
    1ed3:	0f 85 2c 09 00 00    	jne    2805 <main+0x1605>
    1ed9:	4c 89 f1             	mov    rcx,r14
    1edc:	ba be 00 00 00       	mov    edx,0xbe
    1ee1:	be 01 00 00 00       	mov    esi,0x1
    1ee6:	48 89 dd             	mov    rbp,rbx
    1ee9:	48 8d 3d 68 18 00 00 	lea    rdi,[rip+0x1868]        # 3758 <_IO_stdin_used+0x758>
    1ef0:	31 db                	xor    ebx,ebx
    1ef2:	e8 b9 f2 ff ff       	call   11b0 <fwrite@plt>
    1ef7:	4a 8d 04 fd 00 00 00 	lea    rax,[r15*8+0x0]
    1efe:	00
    1eff:	31 c9                	xor    ecx,ecx
    1f01:	4c 89 64 24 48       	mov    QWORD PTR [rsp+0x48],r12
    1f06:	48 89 84 24 e8 00 00 	mov    QWORD PTR [rsp+0xe8],rax
    1f0d:	00
    1f0e:	48 b8 2a f8 94 fe 72 	movabs rax,0x3c6ef372fe94f82a
    1f15:	f3 6e 3c
    1f18:	48 0f af 84 24 d0 00 	imul   rax,QWORD PTR [rsp+0xd0]
    1f1f:	00 00
    1f21:	48 89 8c 24 e0 00 00 	mov    QWORD PTR [rsp+0xe0],rcx
    1f28:	00
    1f29:	4c 89 a4 24 c8 00 00 	mov    QWORD PTR [rsp+0xc8],r12
    1f30:	00
    1f31:	48 89 84 24 98 00 00 	mov    QWORD PTR [rsp+0x98],rax
    1f38:	00
    1f39:	48 c7 84 24 c0 00 00 	mov    QWORD PTR [rsp+0xc0],0x0
    1f40:	00 00 00 00 00
    1f45:	49 89 ed             	mov    r13,rbp
    1f48:	48 8b ac 24 d0 00 00 	mov    rbp,QWORD PTR [rsp+0xd0]
    1f4f:	00
    1f50:	48 89 9c 24 f0 00 00 	mov    QWORD PTR [rsp+0xf0],rbx
    1f57:	00
    1f58:	48 8b 84 24 a8 00 00 	mov    rax,QWORD PTR [rsp+0xa8]
    1f5f:	00
    1f60:	48 8b 9c 24 c0 00 00 	mov    rbx,QWORD PTR [rsp+0xc0]
    1f67:	00
    1f68:	48 8b 04 d8          	mov    rax,QWORD PTR [rax+rbx*8]
    1f6c:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    1f71:	48 85 c0             	test   rax,rax
    1f74:	0f 88 3c 07 00 00    	js     26b6 <main+0x14b6>
    1f7a:	48 8b 44 24 08       	mov    rax,QWORD PTR [rsp+0x8]
    1f7f:	be 40 00 00 00       	mov    esi,0x40
    1f84:	48 8d bc 24 40 01 00 	lea    rdi,[rsp+0x140]
    1f8b:	00
    1f8c:	48 c7 84 24 40 01 00 	mov    QWORD PTR [rsp+0x140],0x0
    1f93:	00 00 00 00 00
    1f98:	48 8d 1c 00          	lea    rbx,[rax+rax*1]
    1f9c:	48 89 da             	mov    rdx,rbx
    1f9f:	e8 1c f2 ff ff       	call   11c0 <posix_memalign@plt>
    1fa4:	89 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],eax
    1fab:	85 c0                	test   eax,eax
    1fad:	0f 85 90 06 00 00    	jne    2643 <main+0x1443>
    1fb3:	48 8b 84 24 40 01 00 	mov    rax,QWORD PTR [rsp+0x140]
    1fba:	00
    1fbb:	48 85 c0             	test   rax,rax
    1fbe:	0f 84 7f 06 00 00    	je     2643 <main+0x1443>
    1fc4:	48 85 db             	test   rbx,rbx
    1fc7:	74 24                	je     1fed <main+0xded>
    1fc9:	c6 00 07             	mov    BYTE PTR [rax],0x7
    1fcc:	ba 8a ff ff ff       	mov    edx,0xffffff8a
    1fd1:	b8 01 00 00 00       	mov    eax,0x1
    1fd6:	48 8b 8c 24 40 01 00 	mov    rcx,QWORD PTR [rsp+0x140]
    1fdd:	00
    1fde:	88 14 01             	mov    BYTE PTR [rcx+rax*1],dl
    1fe1:	48 83 c0 01          	add    rax,0x1
    1fe5:	83 ea 7d             	sub    edx,0x7d
    1fe8:	48 39 d8             	cmp    rax,rbx
    1feb:	72 e9                	jb     1fd6 <main+0xdd6>
    1fed:	48 8b bc 24 e8 00 00 	mov    rdi,QWORD PTR [rsp+0xe8]
    1ff4:	00
    1ff5:	e8 66 f1 ff ff       	call   1160 <malloc@plt>
    1ffa:	48 89 44 24 10       	mov    QWORD PTR [rsp+0x10],rax
    1fff:	48 85 c0             	test   rax,rax
    2002:	0f 84 c6 07 00 00    	je     27ce <main+0x15ce>
    2008:	48 8b b4 24 28 01 00 	mov    rsi,QWORD PTR [rsp+0x128]
    200f:	00
    2010:	48 8b 44 24 48       	mov    rax,QWORD PTR [rsp+0x48]
    2015:	31 ff                	xor    edi,edi
    2017:	45 31 d2             	xor    r10d,r10d
    201a:	48 bb b9 e5 e4 1c 6d 	movabs rbx,0xbf58476d1ce4e5b9
    2021:	47 58 bf
    2024:	49 bc eb 11 31 13 bb 	movabs r12,0x94d049bb133111eb
    202b:	49 d0 94
    202e:	49 bb c3 f5 28 5c 8f 	movabs r11,0x28f5c28f5c28f5c3
    2035:	c2 f5 28
    2038:	48 89 74 24 50       	mov    QWORD PTR [rsp+0x50],rsi
    203d:	44 8b 40 20          	mov    r8d,DWORD PTR [rax+0x20]
    2041:	48 b8 2a f8 94 fe 72 	movabs rax,0x3c6ef372fe94f82a
    2048:	f3 6e 3c
    204b:	48 89 f1             	mov    rcx,rsi
    204e:	48 01 c6             	add    rsi,rax
    2051:	48 89 f2             	mov    rdx,rsi
    2054:	48 c1 ea 1e          	shr    rdx,0x1e
    2058:	48 31 f2             	xor    rdx,rsi
    205b:	48 0f af d3          	imul   rdx,rbx
    205f:	48 89 d0             	mov    rax,rdx
    2062:	48 c1 e8 1b          	shr    rax,0x1b
    2066:	48 31 d0             	xor    rax,rdx
    2069:	49 0f af c4          	imul   rax,r12
    206d:	48 89 c2             	mov    rdx,rax
    2070:	48 c1 ea 1f          	shr    rdx,0x1f
    2074:	48 31 d0             	xor    rax,rdx
    2077:	31 d2                	xor    edx,edx
    2079:	48 f7 74 24 08       	div    QWORD PTR [rsp+0x8]
    207e:	49 89 d1             	mov    r9,rdx
    2081:	45 85 c0             	test   r8d,r8d
    2084:	7e 59                	jle    20df <main+0xedf>
    2086:	48 ba 15 7c 4a 7f b9 	movabs rdx,0x9e3779b97f4a7c15
    208d:	79 37 9e
    2090:	48 01 d1             	add    rcx,rdx
    2093:	48 89 ca             	mov    rdx,rcx
    2096:	48 c1 ea 1e          	shr    rdx,0x1e
    209a:	48 31 ca             	xor    rdx,rcx
    209d:	48 0f af d3          	imul   rdx,rbx
    20a1:	48 89 d0             	mov    rax,rdx
    20a4:	48 c1 e8 1b          	shr    rax,0x1b
    20a8:	48 31 d0             	xor    rax,rdx
    20ab:	49 0f af c4          	imul   rax,r12
    20af:	48 89 c1             	mov    rcx,rax
    20b2:	48 c1 e9 1f          	shr    rcx,0x1f
    20b6:	48 31 c1             	xor    rcx,rax
    20b9:	48 89 ca             	mov    rdx,rcx
    20bc:	48 c1 ea 02          	shr    rdx,0x2
    20c0:	48 89 d0             	mov    rax,rdx
    20c3:	49 f7 e3             	mul    r11
    20c6:	48 c1 ea 02          	shr    rdx,0x2
    20ca:	48 6b c2 64          	imul   rax,rdx,0x64
    20ce:	48 29 c1             	sub    rcx,rax
    20d1:	41 39 c8             	cmp    r8d,ecx
    20d4:	7e 09                	jle    20df <main+0xedf>
    20d6:	49 83 c2 01          	add    r10,0x1
    20da:	4c 03 4c 24 08       	add    r9,QWORD PTR [rsp+0x8]
    20df:	48 8b 44 24 10       	mov    rax,QWORD PTR [rsp+0x10]
    20e4:	4c 89 0c f8          	mov    QWORD PTR [rax+rdi*8],r9
    20e8:	48 83 c7 01          	add    rdi,0x1
    20ec:	4c 39 ff             	cmp    rdi,r15
    20ef:	0f 82 4c ff ff ff    	jb     2041 <main+0xe41>
    20f5:	66 0f ef db          	pxor   xmm3,xmm3
    20f9:	f2 49 0f 2a df       	cvtsi2sd xmm3,r15
    20fe:	f2 0f 11 5c 24 58    	movsd  QWORD PTR [rsp+0x58],xmm3
    2104:	4d 85 d2             	test   r10,r10
    2107:	0f 88 f4 04 00 00    	js     2601 <main+0x1401>
    210d:	66 0f ef c0          	pxor   xmm0,xmm0
    2111:	f2 49 0f 2a c2       	cvtsi2sd xmm0,r10
    2116:	48 8b 84 24 e0 00 00 	mov    rax,QWORD PTR [rsp+0xe0]
    211d:	00
    211e:	f2 0f 5e 44 24 58    	divsd  xmm0,QWORD PTR [rsp+0x58]
    2124:	45 31 e4             	xor    r12d,r12d
    2127:	48 bb b9 e5 e4 1c 6d 	movabs rbx,0xbf58476d1ce4e5b9
    212e:	47 58 bf
    2131:	4c 89 ac 24 f8 00 00 	mov    QWORD PTR [rsp+0xf8],r13
    2138:	00
    2139:	4d 89 f5             	mov    r13,r14
    213c:	4d 89 fe             	mov    r14,r15
    213f:	48 83 c0 01          	add    rax,0x1
    2143:	f2 0f 11 44 24 68    	movsd  QWORD PTR [rsp+0x68],xmm0
    2149:	48 0f af d8          	imul   rbx,rax
    214d:	48 8d 84 24 90 05 00 	lea    rax,[rsp+0x590]
    2154:	00
    2155:	48 89 44 24 70       	mov    QWORD PTR [rsp+0x70],rax
    215a:	48 8b 84 24 a0 00 00 	mov    rax,QWORD PTR [rsp+0xa0]
    2161:	00
    2162:	48 8b 54 24 50       	mov    rdx,QWORD PTR [rsp+0x50]
    2167:	48 89 ac 24 80 00 00 	mov    QWORD PTR [rsp+0x80],rbp
    216e:	00
    216f:	49 bb 15 7c 4a 7f b9 	movabs r11,0x9e3779b97f4a7c15
    2176:	79 37 9e
    2179:	4c 89 a4 24 00 01 00 	mov    QWORD PTR [rsp+0x100],r12
    2180:	00
    2181:	45 31 c9             	xor    r9d,r9d
    2184:	4a 8b 04 e0          	mov    rax,QWORD PTR [rax+r12*8]
    2188:	48 89 9c 24 08 01 00 	mov    QWORD PTR [rsp+0x108],rbx
    218f:	00
    2190:	48 31 da             	xor    rdx,rbx
    2193:	49 31 d3             	xor    r11,rdx
    2196:	48 89 44 24 60       	mov    QWORD PTR [rsp+0x60],rax
    219b:	89 44 24 18          	mov    DWORD PTR [rsp+0x18],eax
    219f:	90                   	nop
    21a0:	4c 89 4c 24 38       	mov    QWORD PTR [rsp+0x38],r9
    21a5:	31 f6                	xor    esi,esi
    21a7:	4d 89 dc             	mov    r12,r11
    21aa:	4c 89 9c 24 88 00 00 	mov    QWORD PTR [rsp+0x88],r11
    21b1:	00
    21b2:	0f 1f 00             	nop    DWORD PTR [rax]
    21b5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    21bc:	00 00 00 00
    21c0:	48 b8 00 00 00 00 01 	movabs rax,0x100000000
    21c7:	00 00 00
    21ca:	48 89 74 24 30       	mov    QWORD PTR [rsp+0x30],rsi
    21cf:	48 bb b9 e5 e4 1c 6d 	movabs rbx,0xbf58476d1ce4e5b9
    21d6:	47 58 bf
    21d9:	48 bf eb 11 31 13 bb 	movabs rdi,0x94d049bb133111eb
    21e0:	49 d0 94
    21e3:	48 89 84 24 80 01 00 	mov    QWORD PTR [rsp+0x180],rax
    21ea:	00
    21eb:	48 8d ac 24 80 01 00 	lea    rbp,[rsp+0x180]
    21f2:	00
    21f3:	48 b8 15 7c 4a 7f b9 	movabs rax,0x9e3779b97f4a7c15
    21fa:	79 37 9e
    21fd:	c7 84 24 88 01 00 00 	mov    DWORD PTR [rsp+0x188],0x2
    2204:	02 00 00 00
    2208:	4c 01 e0             	add    rax,r12
    220b:	48 89 c2             	mov    rdx,rax
    220e:	48 c1 ea 1e          	shr    rdx,0x1e
    2212:	48 31 c2             	xor    rdx,rax
    2215:	48 0f af d3          	imul   rdx,rbx
    2219:	48 89 d0             	mov    rax,rdx
    221c:	48 c1 e8 1b          	shr    rax,0x1b
    2220:	48 31 d0             	xor    rax,rdx
    2223:	48 0f af c7          	imul   rax,rdi
    2227:	48 89 c1             	mov    rcx,rax
    222a:	48 c1 e9 1f          	shr    rcx,0x1f
    222e:	48 31 c1             	xor    rcx,rax
    2231:	48 b8 ab aa aa aa aa 	movabs rax,0xaaaaaaaaaaaaaaab
    2238:	aa aa aa
    223b:	48 f7 e1             	mul    rcx
    223e:	48 89 d0             	mov    rax,rdx
    2241:	48 83 e2 fe          	and    rdx,0xfffffffffffffffe
    2245:	48 d1 e8             	shr    rax,1
    2248:	48 01 c2             	add    rdx,rax
    224b:	48 b8 2a f8 94 fe 72 	movabs rax,0x3c6ef372fe94f82a
    2252:	f3 6e 3c
    2255:	48 29 d1             	sub    rcx,rdx
    2258:	49 01 c4             	add    r12,rax
    225b:	8b 94 8c 80 01 00 00 	mov    edx,DWORD PTR [rsp+rcx*4+0x180]
    2262:	4c 89 64 24 78       	mov    QWORD PTR [rsp+0x78],r12
    2267:	89 94 24 88 01 00 00 	mov    DWORD PTR [rsp+0x188],edx
    226e:	4c 89 e2             	mov    rdx,r12
    2271:	c7 84 8c 80 01 00 00 	mov    DWORD PTR [rsp+rcx*4+0x180],0x2
    2278:	02 00 00 00
    227c:	48 c1 ea 1e          	shr    rdx,0x1e
    2280:	8b 8c 24 84 01 00 00 	mov    ecx,DWORD PTR [rsp+0x184]
    2287:	4c 31 e2             	xor    rdx,r12
    228a:	49 89 ec             	mov    r12,rbp
    228d:	48 0f af d3          	imul   rdx,rbx
    2291:	48 89 d0             	mov    rax,rdx
    2294:	48 c1 e8 1b          	shr    rax,0x1b
    2298:	48 31 d0             	xor    rax,rdx
    229b:	48 0f af c7          	imul   rax,rdi
    229f:	48 89 c2             	mov    rdx,rax
    22a2:	48 c1 ea 1f          	shr    rdx,0x1f
    22a6:	48 31 d0             	xor    rax,rdx
    22a9:	83 e0 01             	and    eax,0x1
    22ac:	8b 94 84 80 01 00 00 	mov    edx,DWORD PTR [rsp+rax*4+0x180]
    22b3:	89 94 24 84 01 00 00 	mov    DWORD PTR [rsp+0x184],edx
    22ba:	89 8c 84 80 01 00 00 	mov    DWORD PTR [rsp+rax*4+0x180],ecx
    22c1:	4d 63 3c 24          	movsxd r15,DWORD PTR [r12]
    22c5:	48 8b 94 24 30 01 00 	mov    rdx,QWORD PTR [rsp+0x130]
    22cc:	00
    22cd:	48 8d 05 ac 2a 00 00 	lea    rax,[rip+0x2aac]        # 4d80 <run_variant>
    22d4:	48 8b bc 24 40 01 00 	mov    rdi,QWORD PTR [rsp+0x140]
    22db:	00
    22dc:	44 8b 44 24 18       	mov    r8d,DWORD PTR [rsp+0x18]
    22e1:	49 39 d6             	cmp    r14,rdx
    22e4:	4a 8b 2c f8          	mov    rbp,QWORD PTR [rax+r15*8]
    22e8:	48 8b 4c 24 08       	mov    rcx,QWORD PTR [rsp+0x8]
    22ed:	49 0f 46 d6          	cmovbe rdx,r14
    22f1:	48 8b 74 24 10       	mov    rsi,QWORD PTR [rsp+0x10]
    22f6:	ff d5                	call   rbp
    22f8:	48 8b bc 24 40 01 00 	mov    rdi,QWORD PTR [rsp+0x140]
    22ff:	00
    2300:	0f ae e8             	lfence
    2303:	0f 01 f9             	rdtscp
    2306:	48 c1 e2 20          	shl    rdx,0x20
    230a:	89 c0                	mov    eax,eax
    230c:	44 8b 44 24 18       	mov    r8d,DWORD PTR [rsp+0x18]
    2311:	48 8b 4c 24 08       	mov    rcx,QWORD PTR [rsp+0x8]
    2316:	48 89 d3             	mov    rbx,rdx
    2319:	48 8b 74 24 10       	mov    rsi,QWORD PTR [rsp+0x10]
    231e:	4c 89 f2             	mov    rdx,r14
    2321:	48 09 c3             	or     rbx,rax
    2324:	ff d5                	call   rbp
    2326:	0f ae e8             	lfence
    2329:	0f 01 f9             	rdtscp
    232c:	48 89 d1             	mov    rcx,rdx
    232f:	89 c0                	mov    eax,eax
    2331:	48 c1 e1 20          	shl    rcx,0x20
    2335:	48 09 c1             	or     rcx,rax
    2338:	48 29 d9             	sub    rcx,rbx
    233b:	0f 88 9f 02 00 00    	js     25e0 <main+0x13e0>
    2341:	66 0f ef c9          	pxor   xmm1,xmm1
    2345:	f2 48 0f 2a c9       	cvtsi2sd xmm1,rcx
    234a:	4c 89 ef             	mov    rdi,r13
    234d:	48 89 4c 24 28       	mov    QWORD PTR [rsp+0x28],rcx
    2352:	49 c1 e7 04          	shl    r15,0x4
    2356:	49 83 c4 04          	add    r12,0x4
    235a:	48 8d b4 24 10 03 00 	lea    rsi,[rsp+0x310]
    2361:	00
    2362:	f2 0f 5e 4c 24 58    	divsd  xmm1,QWORD PTR [rsp+0x58]
    2368:	f2 0f 11 4c 24 20    	movsd  QWORD PTR [rsp+0x20],xmm1
    236e:	e8 cd 08 00 00       	call   2c40 <csv_write_quoted>
    2373:	4c 89 ee             	mov    rsi,r13
    2376:	bf 2c 00 00 00       	mov    edi,0x2c
    237b:	e8 80 ed ff ff       	call   1100 <fputc@plt>
    2380:	48 8b 74 24 40       	mov    rsi,QWORD PTR [rsp+0x40]
    2385:	4c 89 ef             	mov    rdi,r13
    2388:	e8 b3 08 00 00       	call   2c40 <csv_write_quoted>
    238d:	4c 89 ee             	mov    rsi,r13
    2390:	bf 2c 00 00 00       	mov    edi,0x2c
    2395:	e8 66 ed ff ff       	call   1100 <fputc@plt>
    239a:	48 8b 74 24 70       	mov    rsi,QWORD PTR [rsp+0x70]
    239f:	4c 89 ef             	mov    rdi,r13
    23a2:	e8 99 08 00 00       	call   2c40 <csv_write_quoted>
    23a7:	48 8d 05 f2 29 00 00 	lea    rax,[rip+0x29f2]        # 4da0 <variants>
    23ae:	48 8d 35 94 0d 00 00 	lea    rsi,[rip+0xd94]        # 3149 <_IO_stdin_used+0x149>
    23b5:	4c 89 ef             	mov    rdi,r13
    23b8:	4a 8b 14 38          	mov    rdx,QWORD PTR [rax+r15*1]
    23bc:	31 c0                	xor    eax,eax
    23be:	e8 7d ed ff ff       	call   1140 <fprintf@plt>
    23c3:	48 8d b4 24 10 05 00 	lea    rsi,[rsp+0x510]
    23ca:	00
    23cb:	4c 89 ef             	mov    rdi,r13
    23ce:	e8 6d 08 00 00       	call   2c40 <csv_write_quoted>
    23d3:	48 83 ec 08          	sub    rsp,0x8
    23d7:	4d 89 f1             	mov    r9,r14
    23da:	4c 89 ef             	mov    rdi,r13
    23dd:	8b 84 24 b8 00 00 00 	mov    eax,DWORD PTR [rsp+0xb8]
    23e4:	48 8d 35 ad 14 00 00 	lea    rsi,[rip+0x14ad]        # 3898 <_IO_stdin_used+0x898>
    23eb:	50                   	push   rax
    23ec:	b8 02 00 00 00       	mov    eax,0x2
    23f1:	ff 74 24 60          	push   QWORD PTR [rsp+0x60]
    23f5:	48 8b 4c 24 40       	mov    rcx,QWORD PTR [rsp+0x40]
    23fa:	51                   	push   rcx
    23fb:	ff 74 24 58          	push   QWORD PTR [rsp+0x58]
    23ff:	ff 74 24 58          	push   QWORD PTR [rsp+0x58]
    2403:	f2 0f 10 4c 24 50    	movsd  xmm1,QWORD PTR [rsp+0x50]
    2409:	4c 8b 44 24 38       	mov    r8,QWORD PTR [rsp+0x38]
    240e:	48 8b 4c 24 78       	mov    rcx,QWORD PTR [rsp+0x78]
    2413:	f2 0f 10 84 24 98 00 	movsd  xmm0,QWORD PTR [rsp+0x98]
    241a:	00 00
    241c:	48 8b 94 24 90 00 00 	mov    rdx,QWORD PTR [rsp+0x90]
    2423:	00
    2424:	e8 17 ed ff ff       	call   1140 <fprintf@plt>
    2429:	48 83 c4 30          	add    rsp,0x30
    242d:	48 8d 84 24 8c 01 00 	lea    rax,[rsp+0x18c]
    2434:	00
    2435:	4c 39 e0             	cmp    rax,r12
    2438:	0f 85 83 fe ff ff    	jne    22c1 <main+0x10c1>
    243e:	48 8b 74 24 30       	mov    rsi,QWORD PTR [rsp+0x30]
    2443:	4c 8b 64 24 78       	mov    r12,QWORD PTR [rsp+0x78]
    2448:	48 83 c6 01          	add    rsi,0x1
    244c:	48 3b b4 24 80 00 00 	cmp    rsi,QWORD PTR [rsp+0x80]
    2453:	00
    2454:	0f 82 66 fd ff ff    	jb     21c0 <main+0xfc0>
    245a:	4c 8b 4c 24 38       	mov    r9,QWORD PTR [rsp+0x38]
    245f:	4c 8b 9c 24 88 00 00 	mov    r11,QWORD PTR [rsp+0x88]
    2466:	00
    2467:	4c 03 9c 24 98 00 00 	add    r11,QWORD PTR [rsp+0x98]
    246e:	00
    246f:	49 83 c1 01          	add    r9,0x1
    2473:	4c 3b 8c 24 90 00 00 	cmp    r9,QWORD PTR [rsp+0x90]
    247a:	00
    247b:	0f 82 1f fd ff ff    	jb     21a0 <main+0xfa0>
    2481:	48 8b 9c 24 08 01 00 	mov    rbx,QWORD PTR [rsp+0x108]
    2488:	00
    2489:	4c 8b a4 24 00 01 00 	mov    r12,QWORD PTR [rsp+0x100]
    2490:	00
    2491:	48 b8 b9 e5 e4 1c 6d 	movabs rax,0xbf58476d1ce4e5b9
    2498:	47 58 bf
    249b:	48 8b ac 24 80 00 00 	mov    rbp,QWORD PTR [rsp+0x80]
    24a2:	00
    24a3:	48 01 c3             	add    rbx,rax
    24a6:	48 8b 84 24 b8 00 00 	mov    rax,QWORD PTR [rsp+0xb8]
    24ad:	00
    24ae:	49 83 c4 01          	add    r12,0x1
    24b2:	49 39 c4             	cmp    r12,rax
    24b5:	0f 82 9f fc ff ff    	jb     215a <main+0xf5a>
    24bb:	48 8b 7c 24 10       	mov    rdi,QWORD PTR [rsp+0x10]
    24c0:	48 01 84 24 e0 00 00 	add    QWORD PTR [rsp+0xe0],rax
    24c7:	00
    24c8:	4d 89 f7             	mov    r15,r14
    24cb:	4d 89 ee             	mov    r14,r13
    24ce:	4c 8b ac 24 f8 00 00 	mov    r13,QWORD PTR [rsp+0xf8]
    24d5:	00
    24d6:	e8 65 eb ff ff       	call   1040 <free@plt>
    24db:	48 8b bc 24 40 01 00 	mov    rdi,QWORD PTR [rsp+0x140]
    24e2:	00
    24e3:	e8 58 eb ff ff       	call   1040 <free@plt>
    24e8:	48 8b 9c 24 c0 00 00 	mov    rbx,QWORD PTR [rsp+0xc0]
    24ef:	00
    24f0:	48 39 9c 24 d8 00 00 	cmp    QWORD PTR [rsp+0xd8],rbx
    24f7:	00
    24f8:	0f 84 22 01 00 00    	je     2620 <main+0x1420>
    24fe:	48 8b 84 24 c0 00 00 	mov    rax,QWORD PTR [rsp+0xc0]
    2505:	00
    2506:	48 83 c0 01          	add    rax,0x1
    250a:	48 89 84 24 c0 00 00 	mov    QWORD PTR [rsp+0xc0],rax
    2511:	00
    2512:	e9 41 fa ff ff       	jmp    1f58 <main+0xd58>
    2517:	48 85 ed             	test   rbp,rbp
    251a:	0f 84 95 00 00 00    	je     25b5 <main+0x13b5>
    2520:	4c 8d 6c 2d 00       	lea    r13,[rbp+rbp*1+0x0]
    2525:	48 8b bc 24 a8 00 00 	mov    rdi,QWORD PTR [rsp+0xa8]
    252c:	00
    252d:	4a 8d 34 ed 00 00 00 	lea    rsi,[r13*8+0x0]
    2534:	00
    2535:	e8 36 ec ff ff       	call   1170 <realloc@plt>
    253a:	48 89 84 24 a8 00 00 	mov    QWORD PTR [rsp+0xa8],rax
    2541:	00
    2542:	48 85 c0             	test   rax,rax
    2545:	0f 85 d0 f6 ff ff    	jne    1c1b <main+0xa1b>
    254b:	4c 8b 64 24 18       	mov    r12,QWORD PTR [rsp+0x18]
    2550:	48 8b 6c 24 20       	mov    rbp,QWORD PTR [rsp+0x20]
    2555:	48 89 ef             	mov    rdi,rbp
    2558:	e8 e3 ea ff ff       	call   1040 <free@plt>
    255d:	48 8b 0d bc 2b 00 00 	mov    rcx,QWORD PTR [rip+0x2bbc]        # 5120 <stderr@GLIBC_2.2.5>
    2564:	ba 32 00 00 00       	mov    edx,0x32
    2569:	be 01 00 00 00       	mov    esi,0x1
    256e:	48 8d 3d 33 11 00 00 	lea    rdi,[rip+0x1133]        # 36a8 <_IO_stdin_used+0x6a8>
    2575:	e8 36 ec ff ff       	call   11b0 <fwrite@plt>
    257a:	48 8b bc 24 a0 00 00 	mov    rdi,QWORD PTR [rsp+0xa0]
    2581:	00
    2582:	e8 b9 ea ff ff       	call   1040 <free@plt>
    2587:	4c 89 e7             	mov    rdi,r12
    258a:	e8 b1 ea ff ff       	call   1040 <free@plt>
    258f:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    2596:	00
    2597:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    259e:	00
    259f:	e9 9c ef ff ff       	jmp    1540 <main+0x340>
    25a4:	48 8d 05 8d 0a 00 00 	lea    rax,[rip+0xa8d]        # 3038 <_IO_stdin_used+0x38>
    25ab:	48 89 44 24 40       	mov    QWORD PTR [rsp+0x40],rax
    25b0:	e9 4d f7 ff ff       	jmp    1d02 <main+0xb02>
    25b5:	41 bd 10 00 00 00    	mov    r13d,0x10
    25bb:	e9 65 ff ff ff       	jmp    2525 <main+0x1325>
    25c0:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    25c7:	77 6e 00
    25ca:	48 89 84 24 90 05 00 	mov    QWORD PTR [rsp+0x590],rax
    25d1:	00
    25d2:	e9 82 f7 ff ff       	jmp    1d59 <main+0xb59>
    25d7:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    25de:	00 00
    25e0:	48 89 c8             	mov    rax,rcx
    25e3:	48 89 ca             	mov    rdx,rcx
    25e6:	66 0f ef c9          	pxor   xmm1,xmm1
    25ea:	48 d1 e8             	shr    rax,1
    25ed:	83 e2 01             	and    edx,0x1
    25f0:	48 09 d0             	or     rax,rdx
    25f3:	f2 48 0f 2a c8       	cvtsi2sd xmm1,rax
    25f8:	f2 0f 58 c9          	addsd  xmm1,xmm1
    25fc:	e9 49 fd ff ff       	jmp    234a <main+0x114a>
    2601:	4c 89 d0             	mov    rax,r10
    2604:	41 83 e2 01          	and    r10d,0x1
    2608:	66 0f ef c0          	pxor   xmm0,xmm0
    260c:	48 d1 e8             	shr    rax,1
    260f:	4c 09 d0             	or     rax,r10
    2612:	f2 48 0f 2a c0       	cvtsi2sd xmm0,rax
    2617:	f2 0f 58 c0          	addsd  xmm0,xmm0
    261b:	e9 f6 fa ff ff       	jmp    2116 <main+0xf16>
    2620:	48 8b 9c 24 f0 00 00 	mov    rbx,QWORD PTR [rsp+0xf0]
    2627:	00
    2628:	48 83 44 24 48 24    	add    QWORD PTR [rsp+0x48],0x24
    262e:	4c 89 ed             	mov    rbp,r13
    2631:	49 39 dd             	cmp    r13,rbx
    2634:	0f 84 87 01 00 00    	je     27c1 <main+0x15c1>
    263a:	48 83 c3 01          	add    rbx,0x1
    263e:	e9 f6 f8 ff ff       	jmp    1f39 <main+0xd39>
    2643:	48 8b 3d d6 2a 00 00 	mov    rdi,QWORD PTR [rip+0x2ad6]        # 5120 <stderr@GLIBC_2.2.5>
    264a:	48 89 da             	mov    rdx,rbx
    264d:	48 8d 35 ec 11 00 00 	lea    rsi,[rip+0x11ec]        # 3840 <_IO_stdin_used+0x840>
    2654:	31 c0                	xor    eax,eax
    2656:	4c 8b a4 24 c8 00 00 	mov    r12,QWORD PTR [rsp+0xc8]
    265d:	00
    265e:	e8 dd ea ff ff       	call   1140 <fprintf@plt>
    2663:	c7 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],0x1
    266a:	01 00 00 00
    266e:	4c 39 35 8b 2a 00 00 	cmp    QWORD PTR [rip+0x2a8b],r14        # 5100 <stdout@GLIBC_2.2.5>
    2675:	74 08                	je     267f <main+0x147f>
    2677:	4c 89 f7             	mov    rdi,r14
    267a:	e8 11 ea ff ff       	call   1090 <fclose@plt>
    267f:	48 8b bc 24 a0 00 00 	mov    rdi,QWORD PTR [rsp+0xa0]
    2686:	00
    2687:	e8 b4 e9 ff ff       	call   1040 <free@plt>
    268c:	4c 89 e7             	mov    rdi,r12
    268f:	e8 ac e9 ff ff       	call   1040 <free@plt>
    2694:	48 8b bc 24 a8 00 00 	mov    rdi,QWORD PTR [rsp+0xa8]
    269b:	00
    269c:	e8 9f e9 ff ff       	call   1040 <free@plt>
    26a1:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    26a8:	00
    26a9:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    26b0:	00
    26b1:	e9 d1 f1 ff ff       	jmp    1887 <main+0x687>
    26b6:	48 8b 3d 63 2a 00 00 	mov    rdi,QWORD PTR [rip+0x2a63]        # 5120 <stderr@GLIBC_2.2.5>
    26bd:	48 89 c2             	mov    rdx,rax
    26c0:	48 8d 35 51 11 00 00 	lea    rsi,[rip+0x1151]        # 3818 <_IO_stdin_used+0x818>
    26c7:	31 c0                	xor    eax,eax
    26c9:	4c 8b a4 24 c8 00 00 	mov    r12,QWORD PTR [rsp+0xc8]
    26d0:	00
    26d1:	e8 6a ea ff ff       	call   1140 <fprintf@plt>
    26d6:	c7 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],0x2
    26dd:	02 00 00 00
    26e1:	eb 8b                	jmp    266e <main+0x146e>
    26e3:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    26ea:	77 6e 00
    26ed:	48 89 84 24 50 04 00 	mov    QWORD PTR [rsp+0x450],rax
    26f4:	00
    26f5:	e9 91 f7 ff ff       	jmp    1e8b <main+0xc8b>
    26fa:	48 8d 3d 0a 0a 00 00 	lea    rdi,[rip+0xa0a]        # 310b <_IO_stdin_used+0x10b>
    2701:	e8 2a e9 ff ff       	call   1030 <getenv@plt>
    2706:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    270b:	48 85 c0             	test   rax,rax
    270e:	74 09                	je     2719 <main+0x1519>
    2710:	80 38 00             	cmp    BYTE PTR [rax],0x0
    2713:	0f 85 77 f6 ff ff    	jne    1d90 <main+0xb90>
    2719:	48 8d 05 1f 09 00 00 	lea    rax,[rip+0x91f]        # 303f <_IO_stdin_used+0x3f>
    2720:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    2725:	e9 66 f6 ff ff       	jmp    1d90 <main+0xb90>
    272a:	b9 00 04 00 00       	mov    ecx,0x400
    272f:	e9 c1 f4 ff ff       	jmp    1bf5 <main+0x9f5>
    2734:	b9 01 00 00 00       	mov    ecx,0x1
    2739:	e9 c3 f4 ff ff       	jmp    1c01 <main+0xa01>
    273e:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    2745:	00
    2746:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    274d:	00
    274e:	e9 d0 ed ff ff       	jmp    1523 <main+0x323>
    2753:	48 89 9c 24 c8 05 00 	mov    QWORD PTR [rsp+0x5c8],rbx
    275a:	00
    275b:	4c 89 a4 24 d8 05 00 	mov    QWORD PTR [rsp+0x5d8],r12
    2762:	00
    2763:	e8 48 e9 ff ff       	call   10b0 <__stack_chk_fail@plt>
    2768:	4c 89 ef             	mov    rdi,r13
    276b:	e8 d0 e8 ff ff       	call   1040 <free@plt>
    2770:	e9 ae ed ff ff       	jmp    1523 <main+0x323>
    2775:	4c 89 f7             	mov    rdi,r14
    2778:	e8 c3 e8 ff ff       	call   1040 <free@plt>
    277d:	e9 f7 f4 ff ff       	jmp    1c79 <main+0xa79>
    2782:	31 c0                	xor    eax,eax
    2784:	31 d2                	xor    edx,edx
    2786:	48 c7 84 24 90 00 00 	mov    QWORD PTR [rsp+0x90],0xf
    278d:	00 0f 00 00 00
    2792:	48 8d 3d 79 08 00 00 	lea    rdi,[rip+0x879]        # 3012 <_IO_stdin_used+0x12>
    2799:	48 89 44 24 10       	mov    QWORD PTR [rsp+0x10],rax
    279e:	48 8d 05 5f 08 00 00 	lea    rax,[rip+0x85f]        # 3004 <_IO_stdin_used+0x4>
    27a5:	4c 8d 35 bc 09 00 00 	lea    r14,[rip+0x9bc]        # 3168 <_IO_stdin_used+0x168>
    27ac:	41 bf 40 0d 03 00    	mov    r15d,0x30d40
    27b2:	48 89 54 24 08       	mov    QWORD PTR [rsp+0x8],rdx
    27b7:	48 89 44 24 18       	mov    QWORD PTR [rsp+0x18],rax
    27bc:	e9 06 ec ff ff       	jmp    13c7 <main+0x1c7>
    27c1:	4c 8b a4 24 c8 00 00 	mov    r12,QWORD PTR [rsp+0xc8]
    27c8:	00
    27c9:	e9 a0 fe ff ff       	jmp    266e <main+0x146e>
    27ce:	48 8b 0d 4b 29 00 00 	mov    rcx,QWORD PTR [rip+0x294b]        # 5120 <stderr@GLIBC_2.2.5>
    27d5:	ba 2c 00 00 00       	mov    edx,0x2c
    27da:	be 01 00 00 00       	mov    esi,0x1
    27df:	48 8d 3d 82 10 00 00 	lea    rdi,[rip+0x1082]        # 3868 <_IO_stdin_used+0x868>
    27e6:	4c 8b a4 24 c8 00 00 	mov    r12,QWORD PTR [rsp+0xc8]
    27ed:	00
    27ee:	e8 bd e9 ff ff       	call   11b0 <fwrite@plt>
    27f3:	48 8b bc 24 40 01 00 	mov    rdi,QWORD PTR [rsp+0x140]
    27fa:	00
    27fb:	e8 40 e8 ff ff       	call   1040 <free@plt>
    2800:	e9 5e fe ff ff       	jmp    2663 <main+0x1463>
    2805:	48 8b 7c 24 10       	mov    rdi,QWORD PTR [rsp+0x10]
    280a:	48 8d 35 36 09 00 00 	lea    rsi,[rip+0x936]        # 3147 <_IO_stdin_used+0x147>
    2811:	e8 7a e9 ff ff       	call   1190 <fopen@plt>
    2816:	49 89 c6             	mov    r14,rax
    2819:	48 85 c0             	test   rax,rax
    281c:	0f 85 b7 f6 ff ff    	jne    1ed9 <main+0xcd9>
    2822:	48 8b 44 24 28       	mov    rax,QWORD PTR [rsp+0x28]
    2827:	8b 38                	mov    edi,DWORD PTR [rax]
    2829:	e8 b2 e9 ff ff       	call   11e0 <strerror@plt>
    282e:	48 8b 54 24 10       	mov    rdx,QWORD PTR [rsp+0x10]
    2833:	48 8b 3d e6 28 00 00 	mov    rdi,QWORD PTR [rip+0x28e6]        # 5120 <stderr@GLIBC_2.2.5>
    283a:	48 8d 35 f7 0e 00 00 	lea    rsi,[rip+0xef7]        # 3738 <_IO_stdin_used+0x738>
    2841:	48 89 c1             	mov    rcx,rax
    2844:	31 c0                	xor    eax,eax
    2846:	e8 f5 e8 ff ff       	call   1140 <fprintf@plt>
    284b:	48 8b bc 24 a0 00 00 	mov    rdi,QWORD PTR [rsp+0xa0]
    2852:	00
    2853:	e8 e8 e7 ff ff       	call   1040 <free@plt>
    2858:	4c 89 e7             	mov    rdi,r12
    285b:	e8 e0 e7 ff ff       	call   1040 <free@plt>
    2860:	48 8b bc 24 a8 00 00 	mov    rdi,QWORD PTR [rsp+0xa8]
    2867:	00
    2868:	e8 d3 e7 ff ff       	call   1040 <free@plt>
    286d:	48 8b 9c 24 c8 05 00 	mov    rbx,QWORD PTR [rsp+0x5c8]
    2874:	00
    2875:	c7 84 24 b4 00 00 00 	mov    DWORD PTR [rsp+0xb4],0x1
    287c:	01 00 00 00
    2880:	4c 8b a4 24 d8 05 00 	mov    r12,QWORD PTR [rsp+0x5d8]
    2887:	00
    2888:	e9 fa ef ff ff       	jmp    1887 <main+0x687>
    288d:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    2894:	77 6e 00
    2897:	48 89 84 24 30 04 00 	mov    QWORD PTR [rsp+0x430],rax
    289e:	00
    289f:	e9 b1 f5 ff ff       	jmp    1e55 <main+0xc55>
    28a4:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    28ab:	77 6e 00
    28ae:	48 89 84 24 10 04 00 	mov    QWORD PTR [rsp+0x410],rax
    28b5:	00
    28b6:	e9 79 f5 ff ff       	jmp    1e34 <main+0xc34>
    28bb:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    28c2:	77 6e 00
    28c5:	48 89 84 24 f0 03 00 	mov    QWORD PTR [rsp+0x3f0],rax
    28cc:	00
    28cd:	e9 41 f5 ff ff       	jmp    1e13 <main+0xc13>
    28d2:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    28d9:	77 6e 00
    28dc:	48 89 84 24 d0 03 00 	mov    QWORD PTR [rsp+0x3d0],rax
    28e3:	00
    28e4:	e9 09 f5 ff ff       	jmp    1df2 <main+0xbf2>
    28e9:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    28f0:	77 6e 00
    28f3:	48 89 84 24 50 03 00 	mov    QWORD PTR [rsp+0x350],rax
    28fa:	00
    28fb:	e9 d1 f4 ff ff       	jmp    1dd1 <main+0xbd1>
    2900:	48 8d 35 e9 07 00 00 	lea    rsi,[rip+0x7e9]        # 30f0 <_IO_stdin_used+0xf0>
    2907:	48 89 df             	mov    rdi,rbx
    290a:	e8 41 e7 ff ff       	call   1050 <strcasecmp@plt>
    290f:	85 c0                	test   eax,eax
    2911:	0f 84 d9 f2 ff ff    	je     1bf0 <main+0x9f0>
    2917:	48 8d 35 1b 08 00 00 	lea    rsi,[rip+0x81b]        # 3139 <_IO_stdin_used+0x139>
    291e:	48 89 df             	mov    rdi,rbx
    2921:	e8 2a e7 ff ff       	call   1050 <strcasecmp@plt>
    2926:	85 c0                	test   eax,eax
    2928:	74 17                	je     2941 <main+0x1741>
    292a:	48 8d 35 c3 07 00 00 	lea    rsi,[rip+0x7c3]        # 30f4 <_IO_stdin_used+0xf4>
    2931:	48 89 df             	mov    rdi,rbx
    2934:	e8 17 e7 ff ff       	call   1050 <strcasecmp@plt>
    2939:	85 c0                	test   eax,eax
    293b:	0f 85 0a fc ff ff    	jne    254b <main+0x134b>
    2941:	b9 00 00 00 40       	mov    ecx,0x40000000
    2946:	e9 aa f2 ff ff       	jmp    1bf5 <main+0x9f5>
    294b:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]

0000000000002950 <_start>:
    2950:	f3 0f 1e fa          	endbr64
    2954:	31 ed                	xor    ebp,ebp
    2956:	49 89 d1             	mov    r9,rdx
    2959:	5e                   	pop    rsi
    295a:	48 89 e2             	mov    rdx,rsp
    295d:	48 83 e4 f0          	and    rsp,0xfffffffffffffff0
    2961:	50                   	push   rax
    2962:	54                   	push   rsp
    2963:	45 31 c0             	xor    r8d,r8d
    2966:	31 c9                	xor    ecx,ecx
    2968:	48 8d 3d 91 e8 ff ff 	lea    rdi,[rip+0xffffffffffffe891]        # 1200 <main>
    296f:	ff 15 3b 26 00 00    	call   QWORD PTR [rip+0x263b]        # 4fb0 <__libc_start_main@GLIBC_2.34>
    2975:	f4                   	hlt
    2976:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    297d:	00 00 00

0000000000002980 <deregister_tm_clones>:
    2980:	48 8d 3d 69 27 00 00 	lea    rdi,[rip+0x2769]        # 50f0 <__TMC_END__>
    2987:	48 8d 05 62 27 00 00 	lea    rax,[rip+0x2762]        # 50f0 <__TMC_END__>
    298e:	48 39 f8             	cmp    rax,rdi
    2991:	74 15                	je     29a8 <deregister_tm_clones+0x28>
    2993:	48 8b 05 1e 26 00 00 	mov    rax,QWORD PTR [rip+0x261e]        # 4fb8 <_ITM_deregisterTMCloneTable>
    299a:	48 85 c0             	test   rax,rax
    299d:	74 09                	je     29a8 <deregister_tm_clones+0x28>
    299f:	ff e0                	jmp    rax
    29a1:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    29a8:	c3                   	ret
    29a9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

00000000000029b0 <register_tm_clones>:
    29b0:	48 8d 3d 39 27 00 00 	lea    rdi,[rip+0x2739]        # 50f0 <__TMC_END__>
    29b7:	48 8d 35 32 27 00 00 	lea    rsi,[rip+0x2732]        # 50f0 <__TMC_END__>
    29be:	48 29 fe             	sub    rsi,rdi
    29c1:	48 89 f0             	mov    rax,rsi
    29c4:	48 c1 ee 3f          	shr    rsi,0x3f
    29c8:	48 c1 f8 03          	sar    rax,0x3
    29cc:	48 01 c6             	add    rsi,rax
    29cf:	48 d1 fe             	sar    rsi,1
    29d2:	74 14                	je     29e8 <register_tm_clones+0x38>
    29d4:	48 8b 05 ed 25 00 00 	mov    rax,QWORD PTR [rip+0x25ed]        # 4fc8 <_ITM_registerTMCloneTable>
    29db:	48 85 c0             	test   rax,rax
    29de:	74 08                	je     29e8 <register_tm_clones+0x38>
    29e0:	ff e0                	jmp    rax
    29e2:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    29e8:	c3                   	ret
    29e9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

00000000000029f0 <__do_global_dtors_aux>:
    29f0:	f3 0f 1e fa          	endbr64
    29f4:	80 3d 2d 27 00 00 00 	cmp    BYTE PTR [rip+0x272d],0x0        # 5128 <completed.0>
    29fb:	75 33                	jne    2a30 <__do_global_dtors_aux+0x40>
    29fd:	55                   	push   rbp
    29fe:	48 83 3d ca 25 00 00 	cmp    QWORD PTR [rip+0x25ca],0x0        # 4fd0 <__cxa_finalize@GLIBC_2.2.5>
    2a05:	00
    2a06:	48 89 e5             	mov    rbp,rsp
    2a09:	74 0d                	je     2a18 <__do_global_dtors_aux+0x28>
    2a0b:	48 8b 3d d6 26 00 00 	mov    rdi,QWORD PTR [rip+0x26d6]        # 50e8 <__dso_handle>
    2a12:	ff 15 b8 25 00 00    	call   QWORD PTR [rip+0x25b8]        # 4fd0 <__cxa_finalize@GLIBC_2.2.5>
    2a18:	e8 63 ff ff ff       	call   2980 <deregister_tm_clones>
    2a1d:	c6 05 04 27 00 00 01 	mov    BYTE PTR [rip+0x2704],0x1        # 5128 <completed.0>
    2a24:	5d                   	pop    rbp
    2a25:	c3                   	ret
    2a26:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    2a2d:	00 00 00
    2a30:	c3                   	ret
    2a31:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    2a35:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2a3c:	00 00 00 00

0000000000002a40 <frame_dummy>:
    2a40:	f3 0f 1e fa          	endbr64
    2a44:	e9 67 ff ff ff       	jmp    29b0 <register_tm_clones>
    2a49:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    2a50:	00 00 00
    2a53:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    2a5a:	00 00 00
    2a5d:	0f 1f 00             	nop    DWORD PTR [rax]

0000000000002a60 <load_baseline>:
    2a60:	48 39 d6             	cmp    rsi,rdx
    2a63:	72 0b                	jb     2a70 <load_baseline+0x10>
    2a65:	31 c0                	xor    eax,eax
    2a67:	c3                   	ret
    2a68:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    2a6f:	00
    2a70:	0f b6 04 37          	movzx  eax,BYTE PTR [rdi+rsi*1]
    2a74:	c3                   	ret
    2a75:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2a7c:	00 00 00 00

0000000000002a80 <load_lfence>:
    2a80:	48 39 d6             	cmp    rsi,rdx
    2a83:	72 0b                	jb     2a90 <load_lfence+0x10>
    2a85:	31 c0                	xor    eax,eax
    2a87:	c3                   	ret
    2a88:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    2a8f:	00
    2a90:	0f ae e8             	lfence
    2a93:	0f b6 04 37          	movzx  eax,BYTE PTR [rdi+rsi*1]
    2a97:	c3                   	ret
    2a98:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    2a9f:	00

0000000000002aa0 <load_mask>:
    2aa0:	48 39 d6             	cmp    rsi,rdx
    2aa3:	72 0b                	jb     2ab0 <load_mask+0x10>
    2aa5:	31 c0                	xor    eax,eax
    2aa7:	c3                   	ret
    2aa8:	0f 1f 84 00 00 00 00 	nop    DWORD PTR [rax+rax*1+0x0]
    2aaf:	00
    2ab0:	48 39 d6             	cmp    rsi,rdx
    2ab3:	48 19 d2             	sbb    rdx,rdx
    2ab6:	48 21 d6             	and    rsi,rdx
    2ab9:	0f b6 04 37          	movzx  eax,BYTE PTR [rdi+rsi*1]
    2abd:	c3                   	ret
    2abe:	66 90                	xchg   ax,ax

0000000000002ac0 <run_baseline>:
    2ac0:	48 85 d2             	test   rdx,rdx
    2ac3:	74 5d                	je     2b22 <run_baseline+0x62>
    2ac5:	49 89 c9             	mov    r9,rcx
    2ac8:	4c 8d 14 d6          	lea    r10,[rsi+rdx*8]
    2acc:	48 89 f1             	mov    rcx,rsi
    2acf:	90                   	nop
    2ad0:	48 8b 31             	mov    rsi,QWORD PTR [rcx]
    2ad3:	4c 89 ca             	mov    rdx,r9
    2ad6:	e8 85 ff ff ff       	call   2a60 <load_baseline>
    2adb:	0f b6 c0             	movzx  eax,al
    2ade:	2d 47 86 c8 61       	sub    eax,0x61c88647
    2ae3:	45 85 c0             	test   r8d,r8d
    2ae6:	74 2b                	je     2b13 <run_baseline+0x53>
    2ae8:	31 d2                	xor    edx,edx
    2aea:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2af1:	00 00 00 00
    2af5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2afc:	00 00 00 00
    2b00:	69 c0 0d 66 19 00    	imul   eax,eax,0x19660d
    2b06:	83 c2 01             	add    edx,0x1
    2b09:	05 5f f3 6e 3c       	add    eax,0x3c6ef35f
    2b0e:	41 39 d0             	cmp    r8d,edx
    2b11:	75 ed                	jne    2b00 <run_baseline+0x40>
    2b13:	48 83 c1 08          	add    rcx,0x8
    2b17:	30 05 0c 26 00 00    	xor    BYTE PTR [rip+0x260c],al        # 5129 <e3_sink>
    2b1d:	49 39 ca             	cmp    r10,rcx
    2b20:	75 ae                	jne    2ad0 <run_baseline+0x10>
    2b22:	c3                   	ret
    2b23:	66 90                	xchg   ax,ax
    2b25:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2b2c:	00 00 00 00

0000000000002b30 <run_lfence>:
    2b30:	48 85 d2             	test   rdx,rdx
    2b33:	74 4d                	je     2b82 <run_lfence+0x52>
    2b35:	49 89 cb             	mov    r11,rcx
    2b38:	49 89 d1             	mov    r9,rdx
    2b3b:	49 89 f2             	mov    r10,rsi
    2b3e:	31 c9                	xor    ecx,ecx
    2b40:	49 8b 34 ca          	mov    rsi,QWORD PTR [r10+rcx*8]
    2b44:	4c 89 da             	mov    rdx,r11
    2b47:	e8 34 ff ff ff       	call   2a80 <load_lfence>
    2b4c:	0f b6 c0             	movzx  eax,al
    2b4f:	2d 47 86 c8 61       	sub    eax,0x61c88647
    2b54:	45 85 c0             	test   r8d,r8d
    2b57:	74 1a                	je     2b73 <run_lfence+0x43>
    2b59:	31 d2                	xor    edx,edx
    2b5b:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    2b60:	69 c0 0d 66 19 00    	imul   eax,eax,0x19660d
    2b66:	83 c2 01             	add    edx,0x1
    2b69:	05 5f f3 6e 3c       	add    eax,0x3c6ef35f
    2b6e:	41 39 d0             	cmp    r8d,edx
    2b71:	75 ed                	jne    2b60 <run_lfence+0x30>
    2b73:	48 83 c1 01          	add    rcx,0x1
    2b77:	30 05 ac 25 00 00    	xor    BYTE PTR [rip+0x25ac],al        # 5129 <e3_sink>
    2b7d:	49 39 c9             	cmp    r9,rcx
    2b80:	75 be                	jne    2b40 <run_lfence+0x10>
    2b82:	c3                   	ret
    2b83:	66 90                	xchg   ax,ax
    2b85:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2b8c:	00 00 00 00

0000000000002b90 <run_mask>:
    2b90:	48 85 d2             	test   rdx,rdx
    2b93:	74 4d                	je     2be2 <run_mask+0x52>
    2b95:	49 89 cb             	mov    r11,rcx
    2b98:	49 89 d1             	mov    r9,rdx
    2b9b:	49 89 f2             	mov    r10,rsi
    2b9e:	31 c9                	xor    ecx,ecx
    2ba0:	49 8b 34 ca          	mov    rsi,QWORD PTR [r10+rcx*8]
    2ba4:	4c 89 da             	mov    rdx,r11
    2ba7:	e8 f4 fe ff ff       	call   2aa0 <load_mask>
    2bac:	0f b6 c0             	movzx  eax,al
    2baf:	2d 47 86 c8 61       	sub    eax,0x61c88647
    2bb4:	45 85 c0             	test   r8d,r8d
    2bb7:	74 1a                	je     2bd3 <run_mask+0x43>
    2bb9:	31 d2                	xor    edx,edx
    2bbb:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    2bc0:	69 c0 0d 66 19 00    	imul   eax,eax,0x19660d
    2bc6:	83 c2 01             	add    edx,0x1
    2bc9:	05 5f f3 6e 3c       	add    eax,0x3c6ef35f
    2bce:	41 39 d0             	cmp    r8d,edx
    2bd1:	75 ed                	jne    2bc0 <run_mask+0x30>
    2bd3:	48 83 c1 01          	add    rcx,0x1
    2bd7:	30 05 4c 25 00 00    	xor    BYTE PTR [rip+0x254c],al        # 5129 <e3_sink>
    2bdd:	49 39 c9             	cmp    r9,rcx
    2be0:	75 be                	jne    2ba0 <run_mask+0x10>
    2be2:	c3                   	ret
    2be3:	66 90                	xchg   ax,ax
    2be5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2bec:	00 00 00 00

0000000000002bf0 <usage>:
    2bf0:	48 83 ec 10          	sub    rsp,0x10
    2bf4:	48 89 fa             	mov    rdx,rdi
    2bf7:	48 8b 3d 22 25 00 00 	mov    rdi,QWORD PTR [rip+0x2522]        # 5120 <stderr@GLIBC_2.2.5>
    2bfe:	31 c0                	xor    eax,eax
    2c00:	68 00 01 00 00       	push   0x100
    2c05:	4c 8d 0d f8 03 00 00 	lea    r9,[rip+0x3f8]        # 3004 <_IO_stdin_used+0x4>
    2c0c:	4c 8d 05 55 05 00 00 	lea    r8,[rip+0x555]        # 3168 <_IO_stdin_used+0x168>
    2c13:	68 04 29 35 01       	push   0x1352904
    2c18:	48 8d 0d f3 03 00 00 	lea    rcx,[rip+0x3f3]        # 3012 <_IO_stdin_used+0x12>
    2c1f:	48 8d 35 6a 05 00 00 	lea    rsi,[rip+0x56a]        # 3190 <_IO_stdin_used+0x190>
    2c26:	6a 03                	push   0x3
    2c28:	6a 0f                	push   0xf
    2c2a:	68 40 0d 03 00       	push   0x30d40
    2c2f:	e8 0c e5 ff ff       	call   1140 <fprintf@plt>
    2c34:	48 83 c4 38          	add    rsp,0x38
    2c38:	c3                   	ret
    2c39:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

0000000000002c40 <csv_write_quoted>:
    2c40:	55                   	push   rbp
    2c41:	48 89 fd             	mov    rbp,rdi
    2c44:	53                   	push   rbx
    2c45:	48 89 f3             	mov    rbx,rsi
    2c48:	48 89 fe             	mov    rsi,rdi
    2c4b:	bf 22 00 00 00       	mov    edi,0x22
    2c50:	48 83 ec 08          	sub    rsp,0x8
    2c54:	e8 a7 e4 ff ff       	call   1100 <fputc@plt>
    2c59:	0f b6 03             	movzx  eax,BYTE PTR [rbx]
    2c5c:	84 c0                	test   al,al
    2c5e:	75 19                	jne    2c79 <csv_write_quoted+0x39>
    2c60:	eb 42                	jmp    2ca4 <csv_write_quoted+0x64>
    2c62:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    2c68:	e8 93 e4 ff ff       	call   1100 <fputc@plt>
    2c6d:	0f b6 43 01          	movzx  eax,BYTE PTR [rbx+0x1]
    2c71:	48 83 c3 01          	add    rbx,0x1
    2c75:	84 c0                	test   al,al
    2c77:	74 2b                	je     2ca4 <csv_write_quoted+0x64>
    2c79:	3c 22                	cmp    al,0x22
    2c7b:	74 43                	je     2cc0 <csv_write_quoted+0x80>
    2c7d:	0f be 3b             	movsx  edi,BYTE PTR [rbx]
    2c80:	48 89 ee             	mov    rsi,rbp
    2c83:	40 80 ff 0a          	cmp    dil,0xa
    2c87:	74 06                	je     2c8f <csv_write_quoted+0x4f>
    2c89:	40 80 ff 0d          	cmp    dil,0xd
    2c8d:	75 d9                	jne    2c68 <csv_write_quoted+0x28>
    2c8f:	bf 20 00 00 00       	mov    edi,0x20
    2c94:	48 83 c3 01          	add    rbx,0x1
    2c98:	e8 63 e4 ff ff       	call   1100 <fputc@plt>
    2c9d:	0f b6 03             	movzx  eax,BYTE PTR [rbx]
    2ca0:	84 c0                	test   al,al
    2ca2:	75 d5                	jne    2c79 <csv_write_quoted+0x39>
    2ca4:	48 83 c4 08          	add    rsp,0x8
    2ca8:	48 89 ee             	mov    rsi,rbp
    2cab:	bf 22 00 00 00       	mov    edi,0x22
    2cb0:	5b                   	pop    rbx
    2cb1:	5d                   	pop    rbp
    2cb2:	e9 49 e4 ff ff       	jmp    1100 <fputc@plt>
    2cb7:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    2cbe:	00 00
    2cc0:	48 89 ee             	mov    rsi,rbp
    2cc3:	bf 22 00 00 00       	mov    edi,0x22
    2cc8:	e8 33 e4 ff ff       	call   1100 <fputc@plt>
    2ccd:	eb ae                	jmp    2c7d <csv_write_quoted+0x3d>
    2ccf:	90                   	nop

0000000000002cd0 <parse_ull>:
    2cd0:	48 83 ec 38          	sub    rsp,0x38
    2cd4:	64 48 8b 04 25 28 00 	mov    rax,QWORD PTR fs:0x28
    2cdb:	00 00
    2cdd:	48 89 44 24 18       	mov    QWORD PTR [rsp+0x18],rax
    2ce2:	31 c0                	xor    eax,eax
    2ce4:	48 85 ff             	test   rdi,rdi
    2ce7:	0f 84 8d 00 00 00    	je     2d7a <parse_ull+0xaa>
    2ced:	80 3f 00             	cmp    BYTE PTR [rdi],0x0
    2cf0:	0f 84 84 00 00 00    	je     2d7a <parse_ull+0xaa>
    2cf6:	48 89 5c 24 28       	mov    QWORD PTR [rsp+0x28],rbx
    2cfb:	48 89 6c 24 30       	mov    QWORD PTR [rsp+0x30],rbp
    2d00:	48 89 f5             	mov    rbp,rsi
    2d03:	48 89 7c 24 08       	mov    QWORD PTR [rsp+0x8],rdi
    2d08:	e8 53 e3 ff ff       	call   1060 <__errno_location@plt>
    2d0d:	48 8b 7c 24 08       	mov    rdi,QWORD PTR [rsp+0x8]
    2d12:	48 8d 74 24 10       	lea    rsi,[rsp+0x10]
    2d17:	ba 0a 00 00 00       	mov    edx,0xa
    2d1c:	c7 00 00 00 00 00    	mov    DWORD PTR [rax],0x0
    2d22:	48 89 c3             	mov    rbx,rax
    2d25:	48 c7 44 24 10 00 00 	mov    QWORD PTR [rsp+0x10],0x0
    2d2c:	00 00
    2d2e:	e8 4d e3 ff ff       	call   1080 <__isoc23_strtoull@plt>
    2d33:	48 89 c1             	mov    rcx,rax
    2d36:	8b 03                	mov    eax,DWORD PTR [rbx]
    2d38:	85 c0                	test   eax,eax
    2d3a:	75 34                	jne    2d70 <parse_ull+0xa0>
    2d3c:	48 8b 54 24 10       	mov    rdx,QWORD PTR [rsp+0x10]
    2d41:	48 85 d2             	test   rdx,rdx
    2d44:	74 2a                	je     2d70 <parse_ull+0xa0>
    2d46:	80 3a 00             	cmp    BYTE PTR [rdx],0x0
    2d49:	75 25                	jne    2d70 <parse_ull+0xa0>
    2d4b:	48 89 4d 00          	mov    QWORD PTR [rbp+0x0],rcx
    2d4f:	48 8b 5c 24 28       	mov    rbx,QWORD PTR [rsp+0x28]
    2d54:	48 8b 6c 24 30       	mov    rbp,QWORD PTR [rsp+0x30]
    2d59:	48 8b 54 24 18       	mov    rdx,QWORD PTR [rsp+0x18]
    2d5e:	64 48 2b 14 25 28 00 	sub    rdx,QWORD PTR fs:0x28
    2d65:	00 00
    2d67:	75 18                	jne    2d81 <parse_ull+0xb1>
    2d69:	48 83 c4 38          	add    rsp,0x38
    2d6d:	c3                   	ret
    2d6e:	66 90                	xchg   ax,ax
    2d70:	48 8b 5c 24 28       	mov    rbx,QWORD PTR [rsp+0x28]
    2d75:	48 8b 6c 24 30       	mov    rbp,QWORD PTR [rsp+0x30]
    2d7a:	b8 ff ff ff ff       	mov    eax,0xffffffff
    2d7f:	eb d8                	jmp    2d59 <parse_ull+0x89>
    2d81:	48 89 5c 24 28       	mov    QWORD PTR [rsp+0x28],rbx
    2d86:	48 89 6c 24 30       	mov    QWORD PTR [rsp+0x30],rbp
    2d8b:	e8 20 e3 ff ff       	call   10b0 <__stack_chk_fail@plt>

0000000000002d90 <read_cpuinfo_field>:
    2d90:	48 81 ec 48 02 00 00 	sub    rsp,0x248
    2d97:	4c 89 a4 24 28 02 00 	mov    QWORD PTR [rsp+0x228],r12
    2d9e:	00
    2d9f:	49 89 fc             	mov    r12,rdi
    2da2:	48 8d 3d 7e 02 00 00 	lea    rdi,[rip+0x27e]        # 3027 <_IO_stdin_used+0x27>
    2da9:	4c 89 ac 24 30 02 00 	mov    QWORD PTR [rsp+0x230],r13
    2db0:	00
    2db1:	49 89 f5             	mov    r13,rsi
    2db4:	48 8d 35 6a 02 00 00 	lea    rsi,[rip+0x26a]        # 3025 <_IO_stdin_used+0x25>
    2dbb:	4c 89 b4 24 38 02 00 	mov    QWORD PTR [rsp+0x238],r14
    2dc2:	00
    2dc3:	4c 89 bc 24 40 02 00 	mov    QWORD PTR [rsp+0x240],r15
    2dca:	00
    2dcb:	64 4c 8b 34 25 28 00 	mov    r14,QWORD PTR fs:0x28
    2dd2:	00 00
    2dd4:	4c 89 b4 24 08 02 00 	mov    QWORD PTR [rsp+0x208],r14
    2ddb:	00
    2ddc:	49 89 d6             	mov    r14,rdx
    2ddf:	e8 ac e3 ff ff       	call   1190 <fopen@plt>
    2de4:	48 85 c0             	test   rax,rax
    2de7:	0f 84 66 01 00 00    	je     2f53 <read_cpuinfo_field+0x1c3>
    2ded:	4c 89 e7             	mov    rdi,r12
    2df0:	48 89 9c 24 18 02 00 	mov    QWORD PTR [rsp+0x218],rbx
    2df7:	00
    2df8:	48 89 c3             	mov    rbx,rax
    2dfb:	48 89 ac 24 20 02 00 	mov    QWORD PTR [rsp+0x220],rbp
    2e02:	00
    2e03:	e8 98 e2 ff ff       	call   10a0 <strlen@plt>
    2e08:	48 89 c5             	mov    rbp,rax
    2e0b:	48 89 da             	mov    rdx,rbx
    2e0e:	be 00 02 00 00       	mov    esi,0x200
    2e13:	48 89 e7             	mov    rdi,rsp
    2e16:	e8 05 e3 ff ff       	call   1120 <fgets@plt>
    2e1b:	48 85 c0             	test   rax,rax
    2e1e:	0f 84 17 01 00 00    	je     2f3b <read_cpuinfo_field+0x1ab>
    2e24:	48 89 ea             	mov    rdx,rbp
    2e27:	4c 89 e6             	mov    rsi,r12
    2e2a:	48 89 e7             	mov    rdi,rsp
    2e2d:	e8 3e e2 ff ff       	call   1070 <strncmp@plt>
    2e32:	41 89 c7             	mov    r15d,eax
    2e35:	85 c0                	test   eax,eax
    2e37:	75 d2                	jne    2e0b <read_cpuinfo_field+0x7b>
    2e39:	48 8d 04 2c          	lea    rax,[rsp+rbp*1]
    2e3d:	0f b6 10             	movzx  edx,BYTE PTR [rax]
    2e40:	80 fa 20             	cmp    dl,0x20
    2e43:	75 18                	jne    2e5d <read_cpuinfo_field+0xcd>
    2e45:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2e4c:	00 00 00 00
    2e50:	0f b6 50 01          	movzx  edx,BYTE PTR [rax+0x1]
    2e54:	48 83 c0 01          	add    rax,0x1
    2e58:	80 fa 20             	cmp    dl,0x20
    2e5b:	74 f3                	je     2e50 <read_cpuinfo_field+0xc0>
    2e5d:	80 fa 09             	cmp    dl,0x9
    2e60:	74 ee                	je     2e50 <read_cpuinfo_field+0xc0>
    2e62:	80 fa 3a             	cmp    dl,0x3a
    2e65:	75 a4                	jne    2e0b <read_cpuinfo_field+0x7b>
    2e67:	48 8d 68 01          	lea    rbp,[rax+0x1]
    2e6b:	0f b6 40 01          	movzx  eax,BYTE PTR [rax+0x1]
    2e6f:	3c 09                	cmp    al,0x9
    2e71:	74 0d                	je     2e80 <read_cpuinfo_field+0xf0>
    2e73:	3c 20                	cmp    al,0x20
    2e75:	75 19                	jne    2e90 <read_cpuinfo_field+0x100>
    2e77:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    2e7e:	00 00
    2e80:	0f b6 45 01          	movzx  eax,BYTE PTR [rbp+0x1]
    2e84:	48 83 c5 01          	add    rbp,0x1
    2e88:	3c 20                	cmp    al,0x20
    2e8a:	74 f4                	je     2e80 <read_cpuinfo_field+0xf0>
    2e8c:	3c 09                	cmp    al,0x9
    2e8e:	74 f0                	je     2e80 <read_cpuinfo_field+0xf0>
    2e90:	48 89 ef             	mov    rdi,rbp
    2e93:	e8 08 e2 ff ff       	call   10a0 <strlen@plt>
    2e98:	48 01 e8             	add    rax,rbp
    2e9b:	48 39 c5             	cmp    rbp,rax
    2e9e:	73 2e                	jae    2ece <read_cpuinfo_field+0x13e>
    2ea0:	b9 13 00 80 00       	mov    ecx,0x800013
    2ea5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    2eac:	00 00 00 00
    2eb0:	0f b6 70 ff          	movzx  esi,BYTE PTR [rax-0x1]
    2eb4:	8d 56 f7             	lea    edx,[rsi-0x9]
    2eb7:	80 fa 17             	cmp    dl,0x17
    2eba:	77 12                	ja     2ece <read_cpuinfo_field+0x13e>
    2ebc:	48 0f a3 d1          	bt     rcx,rdx
    2ec0:	73 0c                	jae    2ece <read_cpuinfo_field+0x13e>
    2ec2:	48 83 e8 01          	sub    rax,0x1
    2ec6:	c6 00 00             	mov    BYTE PTR [rax],0x0
    2ec9:	48 39 e8             	cmp    rax,rbp
    2ecc:	75 e2                	jne    2eb0 <read_cpuinfo_field+0x120>
    2ece:	48 89 e9             	mov    rcx,rbp
    2ed1:	48 8d 15 5d 01 00 00 	lea    rdx,[rip+0x15d]        # 3035 <_IO_stdin_used+0x35>
    2ed8:	4c 89 f6             	mov    rsi,r14
    2edb:	4c 89 ef             	mov    rdi,r13
    2ede:	31 c0                	xor    eax,eax
    2ee0:	e8 db e1 ff ff       	call   10c0 <snprintf@plt>
    2ee5:	48 89 df             	mov    rdi,rbx
    2ee8:	e8 a3 e1 ff ff       	call   1090 <fclose@plt>
    2eed:	48 8b 9c 24 18 02 00 	mov    rbx,QWORD PTR [rsp+0x218]
    2ef4:	00
    2ef5:	48 8b ac 24 20 02 00 	mov    rbp,QWORD PTR [rsp+0x220]
    2efc:	00
    2efd:	48 8b 84 24 08 02 00 	mov    rax,QWORD PTR [rsp+0x208]
    2f04:	00
    2f05:	64 48 2b 04 25 28 00 	sub    rax,QWORD PTR fs:0x28
    2f0c:	00 00
    2f0e:	75 4b                	jne    2f5b <read_cpuinfo_field+0x1cb>
    2f10:	44 89 f8             	mov    eax,r15d
    2f13:	4c 8b a4 24 28 02 00 	mov    r12,QWORD PTR [rsp+0x228]
    2f1a:	00
    2f1b:	4c 8b ac 24 30 02 00 	mov    r13,QWORD PTR [rsp+0x230]
    2f22:	00
    2f23:	4c 8b b4 24 38 02 00 	mov    r14,QWORD PTR [rsp+0x238]
    2f2a:	00
    2f2b:	4c 8b bc 24 40 02 00 	mov    r15,QWORD PTR [rsp+0x240]
    2f32:	00
    2f33:	48 81 c4 48 02 00 00 	add    rsp,0x248
    2f3a:	c3                   	ret
    2f3b:	48 89 df             	mov    rdi,rbx
    2f3e:	e8 4d e1 ff ff       	call   1090 <fclose@plt>
    2f43:	48 8b 9c 24 18 02 00 	mov    rbx,QWORD PTR [rsp+0x218]
    2f4a:	00
    2f4b:	48 8b ac 24 20 02 00 	mov    rbp,QWORD PTR [rsp+0x220]
    2f52:	00
    2f53:	41 bf ff ff ff ff    	mov    r15d,0xffffffff
    2f59:	eb a2                	jmp    2efd <read_cpuinfo_field+0x16d>
    2f5b:	48 89 9c 24 18 02 00 	mov    QWORD PTR [rsp+0x218],rbx
    2f62:	00
    2f63:	48 89 ac 24 20 02 00 	mov    QWORD PTR [rsp+0x220],rbp
    2f6a:	00
    2f6b:	e8 40 e1 ff ff       	call   10b0 <__stack_chk_fail@plt>

Disassembly of section .fini:

0000000000002f70 <_fini>:
    2f70:	f3 0f 1e fa          	endbr64
    2f74:	48 83 ec 08          	sub    rsp,0x8
    2f78:	48 83 c4 08          	add    rsp,0x8
    2f7c:	c3                   	ret
