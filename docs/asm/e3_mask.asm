
bin/e3_mask:     file format elf64-x86-64


Disassembly of section .init:

0000000000001000 <_init>:
    1000:	f3 0f 1e fa          	endbr64
    1004:	48 83 ec 08          	sub    rsp,0x8
    1008:	48 8b 05 c1 2f 00 00 	mov    rax,QWORD PTR [rip+0x2fc1]        # 3fd0 <__gmon_start__>
    100f:	48 85 c0             	test   rax,rax
    1012:	74 02                	je     1016 <_init+0x16>
    1014:	ff d0                	call   rax
    1016:	48 83 c4 08          	add    rsp,0x8
    101a:	c3                   	ret

Disassembly of section .plt:

0000000000001020 <getenv@plt-0x10>:
    1020:	ff 35 ca 2f 00 00    	push   QWORD PTR [rip+0x2fca]        # 3ff0 <_GLOBAL_OFFSET_TABLE_+0x8>
    1026:	ff 25 cc 2f 00 00    	jmp    QWORD PTR [rip+0x2fcc]        # 3ff8 <_GLOBAL_OFFSET_TABLE_+0x10>
    102c:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]

0000000000001030 <getenv@plt>:
    1030:	ff 25 ca 2f 00 00    	jmp    QWORD PTR [rip+0x2fca]        # 4000 <getenv@GLIBC_2.2.5>
    1036:	68 00 00 00 00       	push   0x0
    103b:	e9 e0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001040 <__errno_location@plt>:
    1040:	ff 25 c2 2f 00 00    	jmp    QWORD PTR [rip+0x2fc2]        # 4008 <__errno_location@GLIBC_2.2.5>
    1046:	68 01 00 00 00       	push   0x1
    104b:	e9 d0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001050 <strncmp@plt>:
    1050:	ff 25 ba 2f 00 00    	jmp    QWORD PTR [rip+0x2fba]        # 4010 <strncmp@GLIBC_2.2.5>
    1056:	68 02 00 00 00       	push   0x2
    105b:	e9 c0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001060 <__isoc23_strtoull@plt>:
    1060:	ff 25 b2 2f 00 00    	jmp    QWORD PTR [rip+0x2fb2]        # 4018 <__isoc23_strtoull@GLIBC_2.38>
    1066:	68 03 00 00 00       	push   0x3
    106b:	e9 b0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001070 <fclose@plt>:
    1070:	ff 25 aa 2f 00 00    	jmp    QWORD PTR [rip+0x2faa]        # 4020 <fclose@GLIBC_2.2.5>
    1076:	68 04 00 00 00       	push   0x4
    107b:	e9 a0 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001080 <strlen@plt>:
    1080:	ff 25 a2 2f 00 00    	jmp    QWORD PTR [rip+0x2fa2]        # 4028 <strlen@GLIBC_2.2.5>
    1086:	68 05 00 00 00       	push   0x5
    108b:	e9 90 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001090 <__stack_chk_fail@plt>:
    1090:	ff 25 9a 2f 00 00    	jmp    QWORD PTR [rip+0x2f9a]        # 4030 <__stack_chk_fail@GLIBC_2.4>
    1096:	68 06 00 00 00       	push   0x6
    109b:	e9 80 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010a0 <snprintf@plt>:
    10a0:	ff 25 92 2f 00 00    	jmp    QWORD PTR [rip+0x2f92]        # 4038 <snprintf@GLIBC_2.2.5>
    10a6:	68 07 00 00 00       	push   0x7
    10ab:	e9 70 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010b0 <uname@plt>:
    10b0:	ff 25 8a 2f 00 00    	jmp    QWORD PTR [rip+0x2f8a]        # 4040 <uname@GLIBC_2.2.5>
    10b6:	68 08 00 00 00       	push   0x8
    10bb:	e9 60 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010c0 <memset@plt>:
    10c0:	ff 25 82 2f 00 00    	jmp    QWORD PTR [rip+0x2f82]        # 4048 <memset@GLIBC_2.2.5>
    10c6:	68 09 00 00 00       	push   0x9
    10cb:	e9 50 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010d0 <fputc@plt>:
    10d0:	ff 25 7a 2f 00 00    	jmp    QWORD PTR [rip+0x2f7a]        # 4050 <fputc@GLIBC_2.2.5>
    10d6:	68 0a 00 00 00       	push   0xa
    10db:	e9 40 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010e0 <fgets@plt>:
    10e0:	ff 25 72 2f 00 00    	jmp    QWORD PTR [rip+0x2f72]        # 4058 <fgets@GLIBC_2.2.5>
    10e6:	68 0b 00 00 00       	push   0xb
    10eb:	e9 30 ff ff ff       	jmp    1020 <_init+0x20>

00000000000010f0 <strcmp@plt>:
    10f0:	ff 25 6a 2f 00 00    	jmp    QWORD PTR [rip+0x2f6a]        # 4060 <strcmp@GLIBC_2.2.5>
    10f6:	68 0c 00 00 00       	push   0xc
    10fb:	e9 20 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001100 <fprintf@plt>:
    1100:	ff 25 62 2f 00 00    	jmp    QWORD PTR [rip+0x2f62]        # 4068 <fprintf@GLIBC_2.2.5>
    1106:	68 0d 00 00 00       	push   0xd
    110b:	e9 10 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001110 <fopen@plt>:
    1110:	ff 25 5a 2f 00 00    	jmp    QWORD PTR [rip+0x2f5a]        # 4070 <fopen@GLIBC_2.2.5>
    1116:	68 0e 00 00 00       	push   0xe
    111b:	e9 00 ff ff ff       	jmp    1020 <_init+0x20>

0000000000001120 <fwrite@plt>:
    1120:	ff 25 52 2f 00 00    	jmp    QWORD PTR [rip+0x2f52]        # 4078 <fwrite@GLIBC_2.2.5>
    1126:	68 0f 00 00 00       	push   0xf
    112b:	e9 f0 fe ff ff       	jmp    1020 <_init+0x20>

0000000000001130 <strerror@plt>:
    1130:	ff 25 4a 2f 00 00    	jmp    QWORD PTR [rip+0x2f4a]        # 4080 <strerror@GLIBC_2.2.5>
    1136:	68 10 00 00 00       	push   0x10
    113b:	e9 e0 fe ff ff       	jmp    1020 <_init+0x20>

Disassembly of section .text:

0000000000001140 <main>:
    1140:	48 81 ec 78 04 00 00 	sub    rsp,0x478
    1147:	48 89 9c 24 48 04 00 	mov    QWORD PTR [rsp+0x448],rbx
    114e:	00
    114f:	48 89 ac 24 50 04 00 	mov    QWORD PTR [rsp+0x450],rbp
    1156:	00
    1157:	4c 89 ac 24 60 04 00 	mov    QWORD PTR [rsp+0x460],r13
    115e:	00
    115f:	4c 89 b4 24 68 04 00 	mov    QWORD PTR [rsp+0x468],r14
    1166:	00
    1167:	4c 89 bc 24 70 04 00 	mov    QWORD PTR [rsp+0x470],r15
    116e:	00
    116f:	64 48 8b 04 25 28 00 	mov    rax,QWORD PTR fs:0x28
    1176:	00 00
    1178:	48 89 84 24 38 04 00 	mov    QWORD PTR [rsp+0x438],rax
    117f:	00
    1180:	31 c0                	xor    eax,eax
    1182:	48 c7 44 24 10 80 96 	mov    QWORD PTR [rsp+0x10],0x989680
    1189:	98 00
    118b:	48 c7 44 24 18 1e 00 	mov    QWORD PTR [rsp+0x18],0x1e
    1192:	00 00
    1194:	83 ff 01             	cmp    edi,0x1
    1197:	0f 8e e0 07 00 00    	jle    197d <main+0x83d>
    119d:	44 8d 77 fe          	lea    r14d,[rdi-0x2]
    11a1:	41 89 fd             	mov    r13d,edi
    11a4:	49 89 f7             	mov    r15,rsi
    11a7:	bb 02 00 00 00       	mov    ebx,0x2
    11ac:	41 83 e6 fe          	and    r14d,0xfffffffe
    11b0:	4c 89 a4 24 58 04 00 	mov    QWORD PTR [rsp+0x458],r12
    11b7:	00
    11b8:	4c 8d 66 08          	lea    r12,[rsi+0x8]
    11bc:	48 c7 04 24 00 00 00 	mov    QWORD PTR [rsp],0x0
    11c3:	00
    11c4:	41 83 c6 04          	add    r14d,0x4
    11c8:	48 c7 44 24 08 00 00 	mov    QWORD PTR [rsp+0x8],0x0
    11cf:	00 00
    11d1:	eb 25                	jmp    11f8 <main+0xb8>
    11d3:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    11d8:	44 39 eb             	cmp    ebx,r13d
    11db:	7d 49                	jge    1226 <main+0xe6>
    11dd:	89 d8                	mov    eax,ebx
    11df:	49 8b 04 c7          	mov    rax,QWORD PTR [r15+rax*8]
    11e3:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    11e8:	83 c3 02             	add    ebx,0x2
    11eb:	49 83 c4 10          	add    r12,0x10
    11ef:	41 39 de             	cmp    r14d,ebx
    11f2:	0f 84 82 01 00 00    	je     137a <main+0x23a>
    11f8:	49 8b 2c 24          	mov    rbp,QWORD PTR [r12]
    11fc:	48 8d 35 1c 0e 00 00 	lea    rsi,[rip+0xe1c]        # 201f <_IO_stdin_used+0x1f>
    1203:	48 89 ef             	mov    rdi,rbp
    1206:	e8 e5 fe ff ff       	call   10f0 <strcmp@plt>
    120b:	85 c0                	test   eax,eax
    120d:	0f 84 b7 05 00 00    	je     17ca <main+0x68a>
    1213:	48 8d 35 0c 0e 00 00 	lea    rsi,[rip+0xe0c]        # 2026 <_IO_stdin_used+0x26>
    121a:	48 89 ef             	mov    rdi,rbp
    121d:	e8 ce fe ff ff       	call   10f0 <strcmp@plt>
    1222:	85 c0                	test   eax,eax
    1224:	74 b2                	je     11d8 <main+0x98>
    1226:	48 8d 35 06 0e 00 00 	lea    rsi,[rip+0xe06]        # 2033 <_IO_stdin_used+0x33>
    122d:	48 89 ef             	mov    rdi,rbp
    1230:	e8 bb fe ff ff       	call   10f0 <strcmp@plt>
    1235:	85 c0                	test   eax,eax
    1237:	0f 85 ab 00 00 00    	jne    12e8 <main+0x1a8>
    123d:	44 39 eb             	cmp    ebx,r13d
    1240:	0f 8c 4a 05 00 00    	jl     1790 <main+0x650>
    1246:	48 8d 35 f3 0d 00 00 	lea    rsi,[rip+0xdf3]        # 2040 <_IO_stdin_used+0x40>
    124d:	48 89 ef             	mov    rdi,rbp
    1250:	e8 9b fe ff ff       	call   10f0 <strcmp@plt>
    1255:	85 c0                	test   eax,eax
    1257:	0f 85 e3 00 00 00    	jne    1340 <main+0x200>
    125d:	48 8b 3d 7c 2e 00 00 	mov    rdi,QWORD PTR [rip+0x2e7c]        # 40e0 <stderr@GLIBC_2.2.5>
    1264:	48 89 ea             	mov    rdx,rbp
    1267:	48 8d 35 c2 0f 00 00 	lea    rsi,[rip+0xfc2]        # 2230 <_IO_stdin_used+0x230>
    126e:	31 c0                	xor    eax,eax
    1270:	e8 8b fe ff ff       	call   1100 <fprintf@plt>
    1275:	49 8b 17             	mov    rdx,QWORD PTR [r15]
    1278:	48 8b 3d 61 2e 00 00 	mov    rdi,QWORD PTR [rip+0x2e61]        # 40e0 <stderr@GLIBC_2.2.5>
    127f:	31 c0                	xor    eax,eax
    1281:	48 8d 35 20 0e 00 00 	lea    rsi,[rip+0xe20]        # 20a8 <_IO_stdin_used+0xa8>
    1288:	e8 73 fe ff ff       	call   1100 <fprintf@plt>
    128d:	4c 8b a4 24 58 04 00 	mov    r12,QWORD PTR [rsp+0x458]
    1294:	00
    1295:	b9 02 00 00 00       	mov    ecx,0x2
    129a:	48 8b 84 24 38 04 00 	mov    rax,QWORD PTR [rsp+0x438]
    12a1:	00
    12a2:	64 48 2b 04 25 28 00 	sub    rax,QWORD PTR fs:0x28
    12a9:	00 00
    12ab:	0f 85 df 06 00 00    	jne    1990 <main+0x850>
    12b1:	48 8b 9c 24 48 04 00 	mov    rbx,QWORD PTR [rsp+0x448]
    12b8:	00
    12b9:	48 8b ac 24 50 04 00 	mov    rbp,QWORD PTR [rsp+0x450]
    12c0:	00
    12c1:	89 c8                	mov    eax,ecx
    12c3:	4c 8b ac 24 60 04 00 	mov    r13,QWORD PTR [rsp+0x460]
    12ca:	00
    12cb:	4c 8b b4 24 68 04 00 	mov    r14,QWORD PTR [rsp+0x468]
    12d2:	00
    12d3:	4c 8b bc 24 70 04 00 	mov    r15,QWORD PTR [rsp+0x470]
    12da:	00
    12db:	48 81 c4 78 04 00 00 	add    rsp,0x478
    12e2:	c3                   	ret
    12e3:	0f 1f 44 00 00       	nop    DWORD PTR [rax+rax*1+0x0]
    12e8:	48 8d 35 51 0d 00 00 	lea    rsi,[rip+0xd51]        # 2040 <_IO_stdin_used+0x40>
    12ef:	48 89 ef             	mov    rdi,rbp
    12f2:	e8 f9 fd ff ff       	call   10f0 <strcmp@plt>
    12f7:	85 c0                	test   eax,eax
    12f9:	75 45                	jne    1340 <main+0x200>
    12fb:	44 39 eb             	cmp    ebx,r13d
    12fe:	0f 8d 59 ff ff ff    	jge    125d <main+0x11d>
    1304:	89 d8                	mov    eax,ebx
    1306:	48 8d 74 24 18       	lea    rsi,[rsp+0x18]
    130b:	49 8b 3c c7          	mov    rdi,QWORD PTR [r15+rax*8]
    130f:	e8 cc 07 00 00       	call   1ae0 <parse_ull>
    1314:	85 c0                	test   eax,eax
    1316:	0f 84 cc fe ff ff    	je     11e8 <main+0xa8>
    131c:	48 8b 0d bd 2d 00 00 	mov    rcx,QWORD PTR [rip+0x2dbd]        # 40e0 <stderr@GLIBC_2.2.5>
    1323:	ba 27 00 00 00       	mov    edx,0x27
    1328:	be 01 00 00 00       	mov    esi,0x1
    132d:	48 8d 3d d4 0e 00 00 	lea    rdi,[rip+0xed4]        # 2208 <_IO_stdin_used+0x208>
    1334:	e8 e7 fd ff ff       	call   1120 <fwrite@plt>
    1339:	e9 4f ff ff ff       	jmp    128d <main+0x14d>
    133e:	66 90                	xchg   ax,ax
    1340:	48 8d 35 00 0d 00 00 	lea    rsi,[rip+0xd00]        # 2047 <_IO_stdin_used+0x47>
    1347:	48 89 ef             	mov    rdi,rbp
    134a:	e8 a1 fd ff ff       	call   10f0 <strcmp@plt>
    134f:	85 c0                	test   eax,eax
    1351:	0f 85 06 ff ff ff    	jne    125d <main+0x11d>
    1357:	44 39 eb             	cmp    ebx,r13d
    135a:	0f 8d fd fe ff ff    	jge    125d <main+0x11d>
    1360:	89 d8                	mov    eax,ebx
    1362:	83 c3 02             	add    ebx,0x2
    1365:	49 83 c4 10          	add    r12,0x10
    1369:	49 8b 04 c7          	mov    rax,QWORD PTR [r15+rax*8]
    136d:	48 89 04 24          	mov    QWORD PTR [rsp],rax
    1371:	41 39 de             	cmp    r14d,ebx
    1374:	0f 85 7e fe ff ff    	jne    11f8 <main+0xb8>
    137a:	48 83 7c 24 10 00    	cmp    QWORD PTR [rsp+0x10],0x0
    1380:	0f 84 b3 05 00 00    	je     1939 <main+0x7f9>
    1386:	48 8b 44 24 18       	mov    rax,QWORD PTR [rsp+0x18]
    138b:	48 83 e8 01          	sub    rax,0x1
    138f:	48 3d fe ff ff 7f    	cmp    rax,0x7ffffffe
    1395:	0f 87 c0 05 00 00    	ja     195b <main+0x81b>
    139b:	48 8b 1d 1e 2d 00 00 	mov    rbx,QWORD PTR [rip+0x2d1e]        # 40c0 <stdout@GLIBC_2.2.5>
    13a2:	48 83 3c 24 00       	cmp    QWORD PTR [rsp],0x0
    13a7:	74 18                	je     13c1 <main+0x281>
    13a9:	48 8b 3c 24          	mov    rdi,QWORD PTR [rsp]
    13ad:	48 8d 35 99 0c 00 00 	lea    rsi,[rip+0xc99]        # 204d <_IO_stdin_used+0x4d>
    13b4:	e8 37 fd ff ff       	call   10f0 <strcmp@plt>
    13b9:	85 c0                	test   eax,eax
    13bb:	0f 85 cf 04 00 00    	jne    1890 <main+0x750>
    13c1:	4c 8b a4 24 58 04 00 	mov    r12,QWORD PTR [rsp+0x458]
    13c8:	00
    13c9:	ba 80 02 00 00       	mov    edx,0x280
    13ce:	31 f6                	xor    esi,esi
    13d0:	48 8d bc 24 b0 01 00 	lea    rdi,[rsp+0x1b0]
    13d7:	00
    13d8:	e8 e3 fc ff ff       	call   10c0 <memset@plt>
    13dd:	48 8b 44 24 08       	mov    rax,QWORD PTR [rsp+0x8]
    13e2:	48 85 c0             	test   rax,rax
    13e5:	74 05                	je     13ec <main+0x2ac>
    13e7:	80 38 00             	cmp    BYTE PTR [rax],0x0
    13ea:	75 27                	jne    1413 <main+0x2d3>
    13ec:	48 8d 3d 5e 0c 00 00 	lea    rdi,[rip+0xc5e]        # 2051 <_IO_stdin_used+0x51>
    13f3:	e8 38 fc ff ff       	call   1030 <getenv@plt>
    13f8:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    13fd:	48 85 c0             	test   rax,rax
    1400:	74 05                	je     1407 <main+0x2c7>
    1402:	80 38 00             	cmp    BYTE PTR [rax],0x0
    1405:	75 0c                	jne    1413 <main+0x2d3>
    1407:	48 8d 05 09 0c 00 00 	lea    rax,[rip+0xc09]        # 2017 <_IO_stdin_used+0x17>
    140e:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    1413:	48 8b 4c 24 08       	mov    rcx,QWORD PTR [rsp+0x8]
    1418:	be 40 00 00 00       	mov    esi,0x40
    141d:	31 c0                	xor    eax,eax
    141f:	48 8d 15 ee 0b 00 00 	lea    rdx,[rip+0xbee]        # 2014 <_IO_stdin_used+0x14>
    1426:	48 8d bc 24 b0 01 00 	lea    rdi,[rsp+0x1b0]
    142d:	00
    142e:	e8 6d fc ff ff       	call   10a0 <snprintf@plt>
    1433:	ba 80 00 00 00       	mov    edx,0x80
    1438:	48 8d b4 24 f0 01 00 	lea    rsi,[rsp+0x1f0]
    143f:	00
    1440:	48 8d 3d 15 0c 00 00 	lea    rdi,[rip+0xc15]        # 205c <_IO_stdin_used+0x5c>
    1447:	e8 54 07 00 00       	call   1ba0 <read_cpuinfo_field>
    144c:	85 c0                	test   eax,eax
    144e:	0f 85 0e 04 00 00    	jne    1862 <main+0x722>
    1454:	ba 20 00 00 00       	mov    edx,0x20
    1459:	48 8d b4 24 70 02 00 	lea    rsi,[rsp+0x270]
    1460:	00
    1461:	48 8d 3d ff 0b 00 00 	lea    rdi,[rip+0xbff]        # 2067 <_IO_stdin_used+0x67>
    1468:	e8 33 07 00 00       	call   1ba0 <read_cpuinfo_field>
    146d:	85 c0                	test   eax,eax
    146f:	0f 85 d6 03 00 00    	jne    184b <main+0x70b>
    1475:	ba 20 00 00 00       	mov    edx,0x20
    147a:	48 8d b4 24 90 02 00 	lea    rsi,[rsp+0x290]
    1481:	00
    1482:	48 8d 3d e9 0b 00 00 	lea    rdi,[rip+0xbe9]        # 2072 <_IO_stdin_used+0x72>
    1489:	e8 12 07 00 00       	call   1ba0 <read_cpuinfo_field>
    148e:	85 c0                	test   eax,eax
    1490:	0f 85 9e 03 00 00    	jne    1834 <main+0x6f4>
    1496:	ba 20 00 00 00       	mov    edx,0x20
    149b:	48 8d b4 24 b0 02 00 	lea    rsi,[rsp+0x2b0]
    14a2:	00
    14a3:	48 8d 3d ce 0b 00 00 	lea    rdi,[rip+0xbce]        # 2078 <_IO_stdin_used+0x78>
    14aa:	e8 f1 06 00 00       	call   1ba0 <read_cpuinfo_field>
    14af:	85 c0                	test   eax,eax
    14b1:	0f 85 66 03 00 00    	jne    181d <main+0x6dd>
    14b7:	ba 20 00 00 00       	mov    edx,0x20
    14bc:	48 8d b4 24 d0 02 00 	lea    rsi,[rsp+0x2d0]
    14c3:	00
    14c4:	48 8d 3d b6 0b 00 00 	lea    rdi,[rip+0xbb6]        # 2081 <_IO_stdin_used+0x81>
    14cb:	e8 d0 06 00 00       	call   1ba0 <read_cpuinfo_field>
    14d0:	85 c0                	test   eax,eax
    14d2:	0f 85 a1 03 00 00    	jne    1879 <main+0x739>
    14d8:	48 8d 7c 24 20       	lea    rdi,[rsp+0x20]
    14dd:	e8 ce fb ff ff       	call   10b0 <uname@plt>
    14e2:	85 c0                	test   eax,eax
    14e4:	0f 84 0b 03 00 00    	je     17f5 <main+0x6b5>
    14ea:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    14f1:	77 6e 00
    14f4:	48 89 84 24 f0 02 00 	mov    QWORD PTR [rsp+0x2f0],rax
    14fb:	00
    14fc:	66 0f 6f 05 dc 0f 00 	movdqa xmm0,XMMWORD PTR [rip+0xfdc]        # 24e0 <array1+0xa0>
    1503:	00
    1504:	b9 16 00 00 00       	mov    ecx,0x16
    1509:	48 8d bc 24 b0 03 00 	lea    rdi,[rsp+0x3b0]
    1510:	00
    1511:	48 8d 35 c8 0d 00 00 	lea    rsi,[rip+0xdc8]        # 22e0 <_IO_stdin_used+0x2e0>
    1518:	f3 a5                	rep movs DWORD PTR [rdi],DWORD PTR [rsi]
    151a:	ba 00 00 02 00       	mov    edx,0x20000
    151f:	be 01 00 00 00       	mov    esi,0x1
    1524:	48 8d 3d 15 2c 00 00 	lea    rdi,[rip+0x2c15]        # 4140 <array2>
    152b:	0f 29 84 24 70 03 00 	movaps XMMWORD PTR [rsp+0x370],xmm0
    1532:	00
    1533:	48 8d 2d 86 0e 00 00 	lea    rbp,[rip+0xe86]        # 23c0 <indices.0>
    153a:	e8 81 fb ff ff       	call   10c0 <memset@plt>
    153f:	31 c9                	xor    ecx,ecx
    1541:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1545:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    154c:	00 00 00 00
    1550:	89 c8                	mov    eax,ecx
    1552:	83 c1 01             	add    ecx,0x1
    1555:	83 e0 0f             	and    eax,0xf
    1558:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    155d:	e8 3e 05 00 00       	call   1aa0 <victim_function>
    1562:	81 f9 e8 03 00 00    	cmp    ecx,0x3e8
    1568:	75 e6                	jne    1550 <main+0x410>
    156a:	0f ae e8             	lfence
    156d:	ba 79 00 00 00       	mov    edx,0x79
    1572:	48 89 d9             	mov    rcx,rbx
    1575:	be 01 00 00 00       	mov    esi,0x1
    157a:	48 8d 3d b7 0d 00 00 	lea    rdi,[rip+0xdb7]        # 2338 <_IO_stdin_used+0x338>
    1581:	e8 9a fb ff ff       	call   1120 <fwrite@plt>
    1586:	83 7c 24 18 00       	cmp    DWORD PTR [rsp+0x18],0x0
    158b:	0f 8e de 01 00 00    	jle    176f <main+0x62f>
    1591:	48 8d 84 24 f0 02 00 	lea    rax,[rsp+0x2f0]
    1598:	00
    1599:	45 31 ed             	xor    r13d,r13d
    159c:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    15a1:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    15a5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    15ac:	00 00 00 00
    15b0:	0f ae e8             	lfence
    15b3:	0f 01 f9             	rdtscp
    15b6:	48 c1 e2 20          	shl    rdx,0x20
    15ba:	89 c0                	mov    eax,eax
    15bc:	48 8b 74 24 10       	mov    rsi,QWORD PTR [rsp+0x10]
    15c1:	48 09 c2             	or     rdx,rax
    15c4:	49 89 d0             	mov    r8,rdx
    15c7:	48 85 f6             	test   rsi,rsi
    15ca:	74 25                	je     15f1 <main+0x4b1>
    15cc:	31 ff                	xor    edi,edi
    15ce:	31 c9                	xor    ecx,ecx
    15d0:	eb 11                	jmp    15e3 <main+0x4a3>
    15d2:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    15d8:	48 89 c8             	mov    rax,rcx
    15db:	83 e0 0f             	and    eax,0xf
    15de:	48 8b 7c c5 00       	mov    rdi,QWORD PTR [rbp+rax*8+0x0]
    15e3:	e8 b8 04 00 00       	call   1aa0 <victim_function>
    15e8:	48 83 c1 01          	add    rcx,0x1
    15ec:	48 39 f1             	cmp    rcx,rsi
    15ef:	75 e7                	jne    15d8 <main+0x498>
    15f1:	0f ae e8             	lfence
    15f4:	0f 01 f9             	rdtscp
    15f7:	49 89 d7             	mov    r15,rdx
    15fa:	89 c0                	mov    eax,eax
    15fc:	4c 8b 74 24 10       	mov    r14,QWORD PTR [rsp+0x10]
    1601:	49 c1 e7 20          	shl    r15,0x20
    1605:	49 09 c7             	or     r15,rax
    1608:	4d 29 c7             	sub    r15,r8
    160b:	0f 88 07 03 00 00    	js     1918 <main+0x7d8>
    1611:	66 0f ef c0          	pxor   xmm0,xmm0
    1615:	f2 49 0f 2a c7       	cvtsi2sd xmm0,r15
    161a:	4d 85 f6             	test   r14,r14
    161d:	0f 88 cd 02 00 00    	js     18f0 <main+0x7b0>
    1623:	66 0f ef c9          	pxor   xmm1,xmm1
    1627:	f2 49 0f 2a ce       	cvtsi2sd xmm1,r14
    162c:	f2 0f 5e c1          	divsd  xmm0,xmm1
    1630:	48 8d b4 24 b0 01 00 	lea    rsi,[rsp+0x1b0]
    1637:	00
    1638:	48 89 df             	mov    rdi,rbx
    163b:	f2 0f 11 04 24       	movsd  QWORD PTR [rsp],xmm0
    1640:	e8 3b 07 00 00       	call   1d80 <csv_write_quoted>
    1645:	48 89 de             	mov    rsi,rbx
    1648:	bf 2c 00 00 00       	mov    edi,0x2c
    164d:	e8 7e fa ff ff       	call   10d0 <fputc@plt>
    1652:	48 8d b4 24 f0 01 00 	lea    rsi,[rsp+0x1f0]
    1659:	00
    165a:	48 89 df             	mov    rdi,rbx
    165d:	e8 1e 07 00 00       	call   1d80 <csv_write_quoted>
    1662:	48 89 de             	mov    rsi,rbx
    1665:	bf 2c 00 00 00       	mov    edi,0x2c
    166a:	e8 61 fa ff ff       	call   10d0 <fputc@plt>
    166f:	48 8d b4 24 70 02 00 	lea    rsi,[rsp+0x270]
    1676:	00
    1677:	48 89 df             	mov    rdi,rbx
    167a:	e8 01 07 00 00       	call   1d80 <csv_write_quoted>
    167f:	48 89 de             	mov    rsi,rbx
    1682:	bf 2c 00 00 00       	mov    edi,0x2c
    1687:	e8 44 fa ff ff       	call   10d0 <fputc@plt>
    168c:	48 8d b4 24 90 02 00 	lea    rsi,[rsp+0x290]
    1693:	00
    1694:	48 89 df             	mov    rdi,rbx
    1697:	e8 e4 06 00 00       	call   1d80 <csv_write_quoted>
    169c:	48 89 de             	mov    rsi,rbx
    169f:	bf 2c 00 00 00       	mov    edi,0x2c
    16a4:	e8 27 fa ff ff       	call   10d0 <fputc@plt>
    16a9:	48 8d b4 24 b0 02 00 	lea    rsi,[rsp+0x2b0]
    16b0:	00
    16b1:	48 89 df             	mov    rdi,rbx
    16b4:	e8 c7 06 00 00       	call   1d80 <csv_write_quoted>
    16b9:	48 89 de             	mov    rsi,rbx
    16bc:	bf 2c 00 00 00       	mov    edi,0x2c
    16c1:	e8 0a fa ff ff       	call   10d0 <fputc@plt>
    16c6:	48 8d b4 24 d0 02 00 	lea    rsi,[rsp+0x2d0]
    16cd:	00
    16ce:	48 89 df             	mov    rdi,rbx
    16d1:	e8 aa 06 00 00       	call   1d80 <csv_write_quoted>
    16d6:	48 89 de             	mov    rsi,rbx
    16d9:	bf 2c 00 00 00       	mov    edi,0x2c
    16de:	e8 ed f9 ff ff       	call   10d0 <fputc@plt>
    16e3:	48 8b 74 24 08       	mov    rsi,QWORD PTR [rsp+0x8]
    16e8:	48 89 df             	mov    rdi,rbx
    16eb:	e8 90 06 00 00       	call   1d80 <csv_write_quoted>
    16f0:	48 89 de             	mov    rsi,rbx
    16f3:	bf 2c 00 00 00       	mov    edi,0x2c
    16f8:	e8 d3 f9 ff ff       	call   10d0 <fputc@plt>
    16fd:	48 8d b4 24 70 03 00 	lea    rsi,[rsp+0x370]
    1704:	00
    1705:	48 89 df             	mov    rdi,rbx
    1708:	e8 73 06 00 00       	call   1d80 <csv_write_quoted>
    170d:	48 89 de             	mov    rsi,rbx
    1710:	bf 2c 00 00 00       	mov    edi,0x2c
    1715:	e8 b6 f9 ff ff       	call   10d0 <fputc@plt>
    171a:	48 8d b4 24 b0 03 00 	lea    rsi,[rsp+0x3b0]
    1721:	00
    1722:	48 89 df             	mov    rdi,rbx
    1725:	e8 56 06 00 00       	call   1d80 <csv_write_quoted>
    172a:	48 89 de             	mov    rsi,rbx
    172d:	bf 2c 00 00 00       	mov    edi,0x2c
    1732:	e8 99 f9 ff ff       	call   10d0 <fputc@plt>
    1737:	f2 0f 10 04 24       	movsd  xmm0,QWORD PTR [rsp]
    173c:	45 89 e8             	mov    r8d,r13d
    173f:	4d 89 f9             	mov    r9,r15
    1742:	4c 89 f1             	mov    rcx,r14
    1745:	48 89 df             	mov    rdi,rbx
    1748:	b8 01 00 00 00       	mov    eax,0x1
    174d:	41 83 c5 01          	add    r13d,0x1
    1751:	48 8d 15 33 09 00 00 	lea    rdx,[rip+0x933]        # 208b <_IO_stdin_used+0x8b>
    1758:	48 8d 35 31 09 00 00 	lea    rsi,[rip+0x931]        # 2090 <_IO_stdin_used+0x90>
    175f:	e8 9c f9 ff ff       	call   1100 <fprintf@plt>
    1764:	44 3b 6c 24 18       	cmp    r13d,DWORD PTR [rsp+0x18]
    1769:	0f 8c 41 fe ff ff    	jl     15b0 <main+0x470>
    176f:	48 39 1d 4a 29 00 00 	cmp    QWORD PTR [rip+0x294a],rbx        # 40c0 <stdout@GLIBC_2.2.5>
    1776:	74 08                	je     1780 <main+0x640>
    1778:	48 89 df             	mov    rdi,rbx
    177b:	e8 f0 f8 ff ff       	call   1070 <fclose@plt>
    1780:	31 c9                	xor    ecx,ecx
    1782:	e9 13 fb ff ff       	jmp    129a <main+0x15a>
    1787:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    178e:	00 00
    1790:	89 d8                	mov    eax,ebx
    1792:	48 8d 74 24 10       	lea    rsi,[rsp+0x10]
    1797:	49 8b 3c c7          	mov    rdi,QWORD PTR [r15+rax*8]
    179b:	e8 40 03 00 00       	call   1ae0 <parse_ull>
    17a0:	85 c0                	test   eax,eax
    17a2:	0f 84 40 fa ff ff    	je     11e8 <main+0xa8>
    17a8:	48 8b 0d 31 29 00 00 	mov    rcx,QWORD PTR [rip+0x2931]        # 40e0 <stderr@GLIBC_2.2.5>
    17af:	ba 2d 00 00 00       	mov    edx,0x2d
    17b4:	be 01 00 00 00       	mov    esi,0x1
    17b9:	48 8d 3d 18 0a 00 00 	lea    rdi,[rip+0xa18]        # 21d8 <_IO_stdin_used+0x1d8>
    17c0:	e8 5b f9 ff ff       	call   1120 <fwrite@plt>
    17c5:	e9 c3 fa ff ff       	jmp    128d <main+0x14d>
    17ca:	49 8b 17             	mov    rdx,QWORD PTR [r15]
    17cd:	48 8b 3d 0c 29 00 00 	mov    rdi,QWORD PTR [rip+0x290c]        # 40e0 <stderr@GLIBC_2.2.5>
    17d4:	89 04 24             	mov    DWORD PTR [rsp],eax
    17d7:	31 c0                	xor    eax,eax
    17d9:	48 8d 35 c8 08 00 00 	lea    rsi,[rip+0x8c8]        # 20a8 <_IO_stdin_used+0xa8>
    17e0:	e8 1b f9 ff ff       	call   1100 <fprintf@plt>
    17e5:	8b 0c 24             	mov    ecx,DWORD PTR [rsp]
    17e8:	4c 8b a4 24 58 04 00 	mov    r12,QWORD PTR [rsp+0x458]
    17ef:	00
    17f0:	e9 a5 fa ff ff       	jmp    129a <main+0x15a>
    17f5:	48 8d 8c 24 a2 00 00 	lea    rcx,[rsp+0xa2]
    17fc:	00
    17fd:	be 80 00 00 00       	mov    esi,0x80
    1802:	31 c0                	xor    eax,eax
    1804:	48 8d 15 09 08 00 00 	lea    rdx,[rip+0x809]        # 2014 <_IO_stdin_used+0x14>
    180b:	48 8d bc 24 f0 02 00 	lea    rdi,[rsp+0x2f0]
    1812:	00
    1813:	e8 88 f8 ff ff       	call   10a0 <snprintf@plt>
    1818:	e9 df fc ff ff       	jmp    14fc <main+0x3bc>
    181d:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    1824:	77 6e 00
    1827:	48 89 84 24 b0 02 00 	mov    QWORD PTR [rsp+0x2b0],rax
    182e:	00
    182f:	e9 83 fc ff ff       	jmp    14b7 <main+0x377>
    1834:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    183b:	77 6e 00
    183e:	48 89 84 24 90 02 00 	mov    QWORD PTR [rsp+0x290],rax
    1845:	00
    1846:	e9 4b fc ff ff       	jmp    1496 <main+0x356>
    184b:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    1852:	77 6e 00
    1855:	48 89 84 24 70 02 00 	mov    QWORD PTR [rsp+0x270],rax
    185c:	00
    185d:	e9 13 fc ff ff       	jmp    1475 <main+0x335>
    1862:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    1869:	77 6e 00
    186c:	48 89 84 24 f0 01 00 	mov    QWORD PTR [rsp+0x1f0],rax
    1873:	00
    1874:	e9 db fb ff ff       	jmp    1454 <main+0x314>
    1879:	48 b8 75 6e 6b 6e 6f 	movabs rax,0x6e776f6e6b6e75
    1880:	77 6e 00
    1883:	48 89 84 24 d0 02 00 	mov    QWORD PTR [rsp+0x2d0],rax
    188a:	00
    188b:	e9 48 fc ff ff       	jmp    14d8 <main+0x398>
    1890:	48 8b 3c 24          	mov    rdi,QWORD PTR [rsp]
    1894:	48 8d 35 b4 07 00 00 	lea    rsi,[rip+0x7b4]        # 204f <_IO_stdin_used+0x4f>
    189b:	e8 70 f8 ff ff       	call   1110 <fopen@plt>
    18a0:	48 89 c3             	mov    rbx,rax
    18a3:	48 85 c0             	test   rax,rax
    18a6:	0f 85 15 fb ff ff    	jne    13c1 <main+0x281>
    18ac:	e8 8f f7 ff ff       	call   1040 <__errno_location@plt>
    18b1:	8b 38                	mov    edi,DWORD PTR [rax]
    18b3:	e8 78 f8 ff ff       	call   1130 <strerror@plt>
    18b8:	48 8b 14 24          	mov    rdx,QWORD PTR [rsp]
    18bc:	48 8b 3d 1d 28 00 00 	mov    rdi,QWORD PTR [rip+0x281d]        # 40e0 <stderr@GLIBC_2.2.5>
    18c3:	48 8d 35 f6 09 00 00 	lea    rsi,[rip+0x9f6]        # 22c0 <_IO_stdin_used+0x2c0>
    18ca:	48 89 c1             	mov    rcx,rax
    18cd:	31 c0                	xor    eax,eax
    18cf:	e8 2c f8 ff ff       	call   1100 <fprintf@plt>
    18d4:	4c 8b a4 24 58 04 00 	mov    r12,QWORD PTR [rsp+0x458]
    18db:	00
    18dc:	b9 01 00 00 00       	mov    ecx,0x1
    18e1:	e9 b4 f9 ff ff       	jmp    129a <main+0x15a>
    18e6:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    18ed:	00 00 00
    18f0:	4c 89 f0             	mov    rax,r14
    18f3:	4c 89 f2             	mov    rdx,r14
    18f6:	66 0f ef c9          	pxor   xmm1,xmm1
    18fa:	48 d1 e8             	shr    rax,1
    18fd:	83 e2 01             	and    edx,0x1
    1900:	48 09 d0             	or     rax,rdx
    1903:	f2 48 0f 2a c8       	cvtsi2sd xmm1,rax
    1908:	f2 0f 58 c9          	addsd  xmm1,xmm1
    190c:	e9 1b fd ff ff       	jmp    162c <main+0x4ec>
    1911:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    1918:	4c 89 f8             	mov    rax,r15
    191b:	4c 89 fa             	mov    rdx,r15
    191e:	66 0f ef c0          	pxor   xmm0,xmm0
    1922:	48 d1 e8             	shr    rax,1
    1925:	83 e2 01             	and    edx,0x1
    1928:	48 09 d0             	or     rax,rdx
    192b:	f2 48 0f 2a c0       	cvtsi2sd xmm0,rax
    1930:	f2 0f 58 c0          	addsd  xmm0,xmm0
    1934:	e9 e1 fc ff ff       	jmp    161a <main+0x4da>
    1939:	48 8b 0d a0 27 00 00 	mov    rcx,QWORD PTR [rip+0x27a0]        # 40e0 <stderr@GLIBC_2.2.5>
    1940:	ba 29 00 00 00       	mov    edx,0x29
    1945:	be 01 00 00 00       	mov    esi,0x1
    194a:	48 8d 3d 0f 09 00 00 	lea    rdi,[rip+0x90f]        # 2260 <_IO_stdin_used+0x260>
    1951:	e8 ca f7 ff ff       	call   1120 <fwrite@plt>
    1956:	e9 32 f9 ff ff       	jmp    128d <main+0x14d>
    195b:	48 8b 0d 7e 27 00 00 	mov    rcx,QWORD PTR [rip+0x277e]        # 40e0 <stderr@GLIBC_2.2.5>
    1962:	ba 2a 00 00 00       	mov    edx,0x2a
    1967:	be 01 00 00 00       	mov    esi,0x1
    196c:	48 8d 3d 1d 09 00 00 	lea    rdi,[rip+0x91d]        # 2290 <_IO_stdin_used+0x290>
    1973:	e8 a8 f7 ff ff       	call   1120 <fwrite@plt>
    1978:	e9 10 f9 ff ff       	jmp    128d <main+0x14d>
    197d:	31 c0                	xor    eax,eax
    197f:	48 8b 1d 3a 27 00 00 	mov    rbx,QWORD PTR [rip+0x273a]        # 40c0 <stdout@GLIBC_2.2.5>
    1986:	48 89 44 24 08       	mov    QWORD PTR [rsp+0x8],rax
    198b:	e9 39 fa ff ff       	jmp    13c9 <main+0x289>
    1990:	4c 89 a4 24 58 04 00 	mov    QWORD PTR [rsp+0x458],r12
    1997:	00
    1998:	e8 f3 f6 ff ff       	call   1090 <__stack_chk_fail@plt>
    199d:	0f 1f 00             	nop    DWORD PTR [rax]

00000000000019a0 <_start>:
    19a0:	f3 0f 1e fa          	endbr64
    19a4:	31 ed                	xor    ebp,ebp
    19a6:	49 89 d1             	mov    r9,rdx
    19a9:	5e                   	pop    rsi
    19aa:	48 89 e2             	mov    rdx,rsp
    19ad:	48 83 e4 f0          	and    rsp,0xfffffffffffffff0
    19b1:	50                   	push   rax
    19b2:	54                   	push   rsp
    19b3:	45 31 c0             	xor    r8d,r8d
    19b6:	31 c9                	xor    ecx,ecx
    19b8:	48 8d 3d 81 f7 ff ff 	lea    rdi,[rip+0xfffffffffffff781]        # 1140 <main>
    19bf:	ff 15 fb 25 00 00    	call   QWORD PTR [rip+0x25fb]        # 3fc0 <__libc_start_main@GLIBC_2.34>
    19c5:	f4                   	hlt
    19c6:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    19cd:	00 00 00

00000000000019d0 <deregister_tm_clones>:
    19d0:	48 8d 3d c9 26 00 00 	lea    rdi,[rip+0x26c9]        # 40a0 <__TMC_END__>
    19d7:	48 8d 05 c2 26 00 00 	lea    rax,[rip+0x26c2]        # 40a0 <__TMC_END__>
    19de:	48 39 f8             	cmp    rax,rdi
    19e1:	74 15                	je     19f8 <deregister_tm_clones+0x28>
    19e3:	48 8b 05 de 25 00 00 	mov    rax,QWORD PTR [rip+0x25de]        # 3fc8 <_ITM_deregisterTMCloneTable>
    19ea:	48 85 c0             	test   rax,rax
    19ed:	74 09                	je     19f8 <deregister_tm_clones+0x28>
    19ef:	ff e0                	jmp    rax
    19f1:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]
    19f8:	c3                   	ret
    19f9:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

0000000000001a00 <register_tm_clones>:
    1a00:	48 8d 3d 99 26 00 00 	lea    rdi,[rip+0x2699]        # 40a0 <__TMC_END__>
    1a07:	48 8d 35 92 26 00 00 	lea    rsi,[rip+0x2692]        # 40a0 <__TMC_END__>
    1a0e:	48 29 fe             	sub    rsi,rdi
    1a11:	48 89 f0             	mov    rax,rsi
    1a14:	48 c1 ee 3f          	shr    rsi,0x3f
    1a18:	48 c1 f8 03          	sar    rax,0x3
    1a1c:	48 01 c6             	add    rsi,rax
    1a1f:	48 d1 fe             	sar    rsi,1
    1a22:	74 14                	je     1a38 <register_tm_clones+0x38>
    1a24:	48 8b 05 ad 25 00 00 	mov    rax,QWORD PTR [rip+0x25ad]        # 3fd8 <_ITM_registerTMCloneTable>
    1a2b:	48 85 c0             	test   rax,rax
    1a2e:	74 08                	je     1a38 <register_tm_clones+0x38>
    1a30:	ff e0                	jmp    rax
    1a32:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    1a38:	c3                   	ret
    1a39:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

0000000000001a40 <__do_global_dtors_aux>:
    1a40:	f3 0f 1e fa          	endbr64
    1a44:	80 3d 9d 26 00 00 00 	cmp    BYTE PTR [rip+0x269d],0x0        # 40e8 <completed.0>
    1a4b:	75 33                	jne    1a80 <__do_global_dtors_aux+0x40>
    1a4d:	55                   	push   rbp
    1a4e:	48 83 3d 8a 25 00 00 	cmp    QWORD PTR [rip+0x258a],0x0        # 3fe0 <__cxa_finalize@GLIBC_2.2.5>
    1a55:	00
    1a56:	48 89 e5             	mov    rbp,rsp
    1a59:	74 0d                	je     1a68 <__do_global_dtors_aux+0x28>
    1a5b:	48 8b 3d 2e 26 00 00 	mov    rdi,QWORD PTR [rip+0x262e]        # 4090 <__dso_handle>
    1a62:	ff 15 78 25 00 00    	call   QWORD PTR [rip+0x2578]        # 3fe0 <__cxa_finalize@GLIBC_2.2.5>
    1a68:	e8 63 ff ff ff       	call   19d0 <deregister_tm_clones>
    1a6d:	c6 05 74 26 00 00 01 	mov    BYTE PTR [rip+0x2674],0x1        # 40e8 <completed.0>
    1a74:	5d                   	pop    rbp
    1a75:	c3                   	ret
    1a76:	66 2e 0f 1f 84 00 00 	cs nop WORD PTR [rax+rax*1+0x0]
    1a7d:	00 00 00
    1a80:	c3                   	ret
    1a81:	0f 1f 40 00          	nop    DWORD PTR [rax+0x0]
    1a85:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    1a8c:	00 00 00 00

0000000000001a90 <frame_dummy>:
    1a90:	f3 0f 1e fa          	endbr64
    1a94:	e9 67 ff ff ff       	jmp    1a00 <register_tm_clones>
    1a99:	0f 1f 80 00 00 00 00 	nop    DWORD PTR [rax+0x0]

0000000000001aa0 <victim_function>:
    1aa0:	8b 05 f2 25 00 00    	mov    eax,DWORD PTR [rip+0x25f2]        # 4098 <array1_size>
    1aa6:	48 8d 15 93 26 00 00 	lea    rdx,[rip+0x2693]        # 4140 <array2>
    1aad:	48 39 c7             	cmp    rdi,rax
    1ab0:	b8 00 00 00 00       	mov    eax,0x0
    1ab5:	48 0f 43 f8          	cmovae rdi,rax
    1ab9:	48 8d 05 80 09 00 00 	lea    rax,[rip+0x980]        # 2440 <array1>
    1ac0:	0f b6 04 38          	movzx  eax,BYTE PTR [rax+rdi*1]
    1ac4:	c1 e0 09             	shl    eax,0x9
    1ac7:	0f b6 04 02          	movzx  eax,BYTE PTR [rdx+rax*1]
    1acb:	20 05 2f 26 00 00    	and    BYTE PTR [rip+0x262f],al        # 4100 <temp>
    1ad1:	c3                   	ret
    1ad2:	0f 1f 00             	nop    DWORD PTR [rax]
    1ad5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    1adc:	00 00 00 00

0000000000001ae0 <parse_ull>:
    1ae0:	48 83 ec 38          	sub    rsp,0x38
    1ae4:	64 48 8b 04 25 28 00 	mov    rax,QWORD PTR fs:0x28
    1aeb:	00 00
    1aed:	48 89 44 24 18       	mov    QWORD PTR [rsp+0x18],rax
    1af2:	31 c0                	xor    eax,eax
    1af4:	48 85 ff             	test   rdi,rdi
    1af7:	0f 84 8d 00 00 00    	je     1b8a <parse_ull+0xaa>
    1afd:	80 3f 00             	cmp    BYTE PTR [rdi],0x0
    1b00:	0f 84 84 00 00 00    	je     1b8a <parse_ull+0xaa>
    1b06:	48 89 5c 24 28       	mov    QWORD PTR [rsp+0x28],rbx
    1b0b:	48 89 6c 24 30       	mov    QWORD PTR [rsp+0x30],rbp
    1b10:	48 89 f5             	mov    rbp,rsi
    1b13:	48 89 7c 24 08       	mov    QWORD PTR [rsp+0x8],rdi
    1b18:	e8 23 f5 ff ff       	call   1040 <__errno_location@plt>
    1b1d:	48 8b 7c 24 08       	mov    rdi,QWORD PTR [rsp+0x8]
    1b22:	48 8d 74 24 10       	lea    rsi,[rsp+0x10]
    1b27:	ba 0a 00 00 00       	mov    edx,0xa
    1b2c:	c7 00 00 00 00 00    	mov    DWORD PTR [rax],0x0
    1b32:	48 89 c3             	mov    rbx,rax
    1b35:	48 c7 44 24 10 00 00 	mov    QWORD PTR [rsp+0x10],0x0
    1b3c:	00 00
    1b3e:	e8 1d f5 ff ff       	call   1060 <__isoc23_strtoull@plt>
    1b43:	48 89 c1             	mov    rcx,rax
    1b46:	8b 03                	mov    eax,DWORD PTR [rbx]
    1b48:	85 c0                	test   eax,eax
    1b4a:	75 34                	jne    1b80 <parse_ull+0xa0>
    1b4c:	48 8b 54 24 10       	mov    rdx,QWORD PTR [rsp+0x10]
    1b51:	48 85 d2             	test   rdx,rdx
    1b54:	74 2a                	je     1b80 <parse_ull+0xa0>
    1b56:	80 3a 00             	cmp    BYTE PTR [rdx],0x0
    1b59:	75 25                	jne    1b80 <parse_ull+0xa0>
    1b5b:	48 89 4d 00          	mov    QWORD PTR [rbp+0x0],rcx
    1b5f:	48 8b 5c 24 28       	mov    rbx,QWORD PTR [rsp+0x28]
    1b64:	48 8b 6c 24 30       	mov    rbp,QWORD PTR [rsp+0x30]
    1b69:	48 8b 54 24 18       	mov    rdx,QWORD PTR [rsp+0x18]
    1b6e:	64 48 2b 14 25 28 00 	sub    rdx,QWORD PTR fs:0x28
    1b75:	00 00
    1b77:	75 18                	jne    1b91 <parse_ull+0xb1>
    1b79:	48 83 c4 38          	add    rsp,0x38
    1b7d:	c3                   	ret
    1b7e:	66 90                	xchg   ax,ax
    1b80:	48 8b 5c 24 28       	mov    rbx,QWORD PTR [rsp+0x28]
    1b85:	48 8b 6c 24 30       	mov    rbp,QWORD PTR [rsp+0x30]
    1b8a:	b8 ff ff ff ff       	mov    eax,0xffffffff
    1b8f:	eb d8                	jmp    1b69 <parse_ull+0x89>
    1b91:	48 89 5c 24 28       	mov    QWORD PTR [rsp+0x28],rbx
    1b96:	48 89 6c 24 30       	mov    QWORD PTR [rsp+0x30],rbp
    1b9b:	e8 f0 f4 ff ff       	call   1090 <__stack_chk_fail@plt>

0000000000001ba0 <read_cpuinfo_field>:
    1ba0:	48 81 ec 48 02 00 00 	sub    rsp,0x248
    1ba7:	4c 89 a4 24 28 02 00 	mov    QWORD PTR [rsp+0x228],r12
    1bae:	00
    1baf:	49 89 fc             	mov    r12,rdi
    1bb2:	48 8d 3d 4d 04 00 00 	lea    rdi,[rip+0x44d]        # 2006 <_IO_stdin_used+0x6>
    1bb9:	4c 89 ac 24 30 02 00 	mov    QWORD PTR [rsp+0x230],r13
    1bc0:	00
    1bc1:	49 89 f5             	mov    r13,rsi
    1bc4:	48 8d 35 39 04 00 00 	lea    rsi,[rip+0x439]        # 2004 <_IO_stdin_used+0x4>
    1bcb:	4c 89 b4 24 38 02 00 	mov    QWORD PTR [rsp+0x238],r14
    1bd2:	00
    1bd3:	4c 89 bc 24 40 02 00 	mov    QWORD PTR [rsp+0x240],r15
    1bda:	00
    1bdb:	64 4c 8b 34 25 28 00 	mov    r14,QWORD PTR fs:0x28
    1be2:	00 00
    1be4:	4c 89 b4 24 08 02 00 	mov    QWORD PTR [rsp+0x208],r14
    1beb:	00
    1bec:	49 89 d6             	mov    r14,rdx
    1bef:	e8 1c f5 ff ff       	call   1110 <fopen@plt>
    1bf4:	48 85 c0             	test   rax,rax
    1bf7:	0f 84 66 01 00 00    	je     1d63 <read_cpuinfo_field+0x1c3>
    1bfd:	4c 89 e7             	mov    rdi,r12
    1c00:	48 89 9c 24 18 02 00 	mov    QWORD PTR [rsp+0x218],rbx
    1c07:	00
    1c08:	48 89 c3             	mov    rbx,rax
    1c0b:	48 89 ac 24 20 02 00 	mov    QWORD PTR [rsp+0x220],rbp
    1c12:	00
    1c13:	e8 68 f4 ff ff       	call   1080 <strlen@plt>
    1c18:	48 89 c5             	mov    rbp,rax
    1c1b:	48 89 da             	mov    rdx,rbx
    1c1e:	be 00 02 00 00       	mov    esi,0x200
    1c23:	48 89 e7             	mov    rdi,rsp
    1c26:	e8 b5 f4 ff ff       	call   10e0 <fgets@plt>
    1c2b:	48 85 c0             	test   rax,rax
    1c2e:	0f 84 17 01 00 00    	je     1d4b <read_cpuinfo_field+0x1ab>
    1c34:	48 89 ea             	mov    rdx,rbp
    1c37:	4c 89 e6             	mov    rsi,r12
    1c3a:	48 89 e7             	mov    rdi,rsp
    1c3d:	e8 0e f4 ff ff       	call   1050 <strncmp@plt>
    1c42:	41 89 c7             	mov    r15d,eax
    1c45:	85 c0                	test   eax,eax
    1c47:	75 d2                	jne    1c1b <read_cpuinfo_field+0x7b>
    1c49:	48 8d 04 2c          	lea    rax,[rsp+rbp*1]
    1c4d:	0f b6 10             	movzx  edx,BYTE PTR [rax]
    1c50:	80 fa 20             	cmp    dl,0x20
    1c53:	75 18                	jne    1c6d <read_cpuinfo_field+0xcd>
    1c55:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    1c5c:	00 00 00 00
    1c60:	0f b6 50 01          	movzx  edx,BYTE PTR [rax+0x1]
    1c64:	48 83 c0 01          	add    rax,0x1
    1c68:	80 fa 20             	cmp    dl,0x20
    1c6b:	74 f3                	je     1c60 <read_cpuinfo_field+0xc0>
    1c6d:	80 fa 09             	cmp    dl,0x9
    1c70:	74 ee                	je     1c60 <read_cpuinfo_field+0xc0>
    1c72:	80 fa 3a             	cmp    dl,0x3a
    1c75:	75 a4                	jne    1c1b <read_cpuinfo_field+0x7b>
    1c77:	48 8d 68 01          	lea    rbp,[rax+0x1]
    1c7b:	0f b6 40 01          	movzx  eax,BYTE PTR [rax+0x1]
    1c7f:	3c 09                	cmp    al,0x9
    1c81:	74 0d                	je     1c90 <read_cpuinfo_field+0xf0>
    1c83:	3c 20                	cmp    al,0x20
    1c85:	75 19                	jne    1ca0 <read_cpuinfo_field+0x100>
    1c87:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    1c8e:	00 00
    1c90:	0f b6 45 01          	movzx  eax,BYTE PTR [rbp+0x1]
    1c94:	48 83 c5 01          	add    rbp,0x1
    1c98:	3c 20                	cmp    al,0x20
    1c9a:	74 f4                	je     1c90 <read_cpuinfo_field+0xf0>
    1c9c:	3c 09                	cmp    al,0x9
    1c9e:	74 f0                	je     1c90 <read_cpuinfo_field+0xf0>
    1ca0:	48 89 ef             	mov    rdi,rbp
    1ca3:	e8 d8 f3 ff ff       	call   1080 <strlen@plt>
    1ca8:	48 01 e8             	add    rax,rbp
    1cab:	48 39 c5             	cmp    rbp,rax
    1cae:	73 2e                	jae    1cde <read_cpuinfo_field+0x13e>
    1cb0:	b9 13 00 80 00       	mov    ecx,0x800013
    1cb5:	66 66 2e 0f 1f 84 00 	data16 cs nop WORD PTR [rax+rax*1+0x0]
    1cbc:	00 00 00 00
    1cc0:	0f b6 70 ff          	movzx  esi,BYTE PTR [rax-0x1]
    1cc4:	8d 56 f7             	lea    edx,[rsi-0x9]
    1cc7:	80 fa 17             	cmp    dl,0x17
    1cca:	77 12                	ja     1cde <read_cpuinfo_field+0x13e>
    1ccc:	48 0f a3 d1          	bt     rcx,rdx
    1cd0:	73 0c                	jae    1cde <read_cpuinfo_field+0x13e>
    1cd2:	48 83 e8 01          	sub    rax,0x1
    1cd6:	c6 00 00             	mov    BYTE PTR [rax],0x0
    1cd9:	48 39 e8             	cmp    rax,rbp
    1cdc:	75 e2                	jne    1cc0 <read_cpuinfo_field+0x120>
    1cde:	48 89 e9             	mov    rcx,rbp
    1ce1:	48 8d 15 2c 03 00 00 	lea    rdx,[rip+0x32c]        # 2014 <_IO_stdin_used+0x14>
    1ce8:	4c 89 f6             	mov    rsi,r14
    1ceb:	4c 89 ef             	mov    rdi,r13
    1cee:	31 c0                	xor    eax,eax
    1cf0:	e8 ab f3 ff ff       	call   10a0 <snprintf@plt>
    1cf5:	48 89 df             	mov    rdi,rbx
    1cf8:	e8 73 f3 ff ff       	call   1070 <fclose@plt>
    1cfd:	48 8b 9c 24 18 02 00 	mov    rbx,QWORD PTR [rsp+0x218]
    1d04:	00
    1d05:	48 8b ac 24 20 02 00 	mov    rbp,QWORD PTR [rsp+0x220]
    1d0c:	00
    1d0d:	48 8b 84 24 08 02 00 	mov    rax,QWORD PTR [rsp+0x208]
    1d14:	00
    1d15:	64 48 2b 04 25 28 00 	sub    rax,QWORD PTR fs:0x28
    1d1c:	00 00
    1d1e:	75 4b                	jne    1d6b <read_cpuinfo_field+0x1cb>
    1d20:	44 89 f8             	mov    eax,r15d
    1d23:	4c 8b a4 24 28 02 00 	mov    r12,QWORD PTR [rsp+0x228]
    1d2a:	00
    1d2b:	4c 8b ac 24 30 02 00 	mov    r13,QWORD PTR [rsp+0x230]
    1d32:	00
    1d33:	4c 8b b4 24 38 02 00 	mov    r14,QWORD PTR [rsp+0x238]
    1d3a:	00
    1d3b:	4c 8b bc 24 40 02 00 	mov    r15,QWORD PTR [rsp+0x240]
    1d42:	00
    1d43:	48 81 c4 48 02 00 00 	add    rsp,0x248
    1d4a:	c3                   	ret
    1d4b:	48 89 df             	mov    rdi,rbx
    1d4e:	e8 1d f3 ff ff       	call   1070 <fclose@plt>
    1d53:	48 8b 9c 24 18 02 00 	mov    rbx,QWORD PTR [rsp+0x218]
    1d5a:	00
    1d5b:	48 8b ac 24 20 02 00 	mov    rbp,QWORD PTR [rsp+0x220]
    1d62:	00
    1d63:	41 bf ff ff ff ff    	mov    r15d,0xffffffff
    1d69:	eb a2                	jmp    1d0d <read_cpuinfo_field+0x16d>
    1d6b:	48 89 9c 24 18 02 00 	mov    QWORD PTR [rsp+0x218],rbx
    1d72:	00
    1d73:	48 89 ac 24 20 02 00 	mov    QWORD PTR [rsp+0x220],rbp
    1d7a:	00
    1d7b:	e8 10 f3 ff ff       	call   1090 <__stack_chk_fail@plt>

0000000000001d80 <csv_write_quoted>:
    1d80:	55                   	push   rbp
    1d81:	48 89 fd             	mov    rbp,rdi
    1d84:	53                   	push   rbx
    1d85:	48 89 f3             	mov    rbx,rsi
    1d88:	48 89 fe             	mov    rsi,rdi
    1d8b:	bf 22 00 00 00       	mov    edi,0x22
    1d90:	48 83 ec 08          	sub    rsp,0x8
    1d94:	e8 37 f3 ff ff       	call   10d0 <fputc@plt>
    1d99:	0f b6 03             	movzx  eax,BYTE PTR [rbx]
    1d9c:	84 c0                	test   al,al
    1d9e:	75 19                	jne    1db9 <csv_write_quoted+0x39>
    1da0:	eb 42                	jmp    1de4 <csv_write_quoted+0x64>
    1da2:	66 0f 1f 44 00 00    	nop    WORD PTR [rax+rax*1+0x0]
    1da8:	e8 23 f3 ff ff       	call   10d0 <fputc@plt>
    1dad:	0f b6 43 01          	movzx  eax,BYTE PTR [rbx+0x1]
    1db1:	48 83 c3 01          	add    rbx,0x1
    1db5:	84 c0                	test   al,al
    1db7:	74 2b                	je     1de4 <csv_write_quoted+0x64>
    1db9:	3c 22                	cmp    al,0x22
    1dbb:	74 43                	je     1e00 <csv_write_quoted+0x80>
    1dbd:	0f be 3b             	movsx  edi,BYTE PTR [rbx]
    1dc0:	48 89 ee             	mov    rsi,rbp
    1dc3:	40 80 ff 0a          	cmp    dil,0xa
    1dc7:	74 06                	je     1dcf <csv_write_quoted+0x4f>
    1dc9:	40 80 ff 0d          	cmp    dil,0xd
    1dcd:	75 d9                	jne    1da8 <csv_write_quoted+0x28>
    1dcf:	bf 20 00 00 00       	mov    edi,0x20
    1dd4:	48 83 c3 01          	add    rbx,0x1
    1dd8:	e8 f3 f2 ff ff       	call   10d0 <fputc@plt>
    1ddd:	0f b6 03             	movzx  eax,BYTE PTR [rbx]
    1de0:	84 c0                	test   al,al
    1de2:	75 d5                	jne    1db9 <csv_write_quoted+0x39>
    1de4:	48 83 c4 08          	add    rsp,0x8
    1de8:	48 89 ee             	mov    rsi,rbp
    1deb:	bf 22 00 00 00       	mov    edi,0x22
    1df0:	5b                   	pop    rbx
    1df1:	5d                   	pop    rbp
    1df2:	e9 d9 f2 ff ff       	jmp    10d0 <fputc@plt>
    1df7:	66 0f 1f 84 00 00 00 	nop    WORD PTR [rax+rax*1+0x0]
    1dfe:	00 00
    1e00:	48 89 ee             	mov    rsi,rbp
    1e03:	bf 22 00 00 00       	mov    edi,0x22
    1e08:	e8 c3 f2 ff ff       	call   10d0 <fputc@plt>
    1e0d:	eb ae                	jmp    1dbd <csv_write_quoted+0x3d>

Disassembly of section .fini:

0000000000001e10 <_fini>:
    1e10:	f3 0f 1e fa          	endbr64
    1e14:	48 83 ec 08          	sub    rsp,0x8
    1e18:	48 83 c4 08          	add    rsp,0x8
    1e1c:	c3                   	ret
