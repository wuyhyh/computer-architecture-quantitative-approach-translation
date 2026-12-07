# 全书结构与页码

页码均从 1 开始。物理页见 `page-map.csv`；印刷页为该页实际编号或按相邻页推定。章前的章内目录页计入该章。同页开始的相邻小节共享该物理页，提取后须按实际标题边界裁分；逐页映射的 `unit` 用 `|` 列出两个单元。

| 部分 | 英文标题 | 物理页 | 印刷起页 |
|---|---|---:|---|
| front | Front matter | 1–16 | 无 |
| 1 | Fundamentals of Quantitative Design and Analysis | 17–108 | 1 |
| 2 | Memory Hierarchy Design | 109–190 | 93 |
| 3 | Instruction-Level Parallelism and Its Exploitation | 191–302 | 175 |
| 4 | Data-Level Parallelism in Vector, SIMD, and GPU Architectures | 303–394 | 287 |
| 5 | Thread-Level Parallelism | 395–484 | 379 |
| 6 | Warehouse-Scale Architectures for Utility Computing | 485–600 | 469 |
| 7 | Domain-Specific Architectures | 601–666 | 585 |
| A | Instruction Set Principles | 667–722 | A-1 |
| B | Review of Memory Hierarchy | 723–792 | B-1 |
| C | Pipelining: Basic and Intermediate Concepts | 793–872 | C-1 |
| D | Storage Systems | 873–942 | D-1 |
| E | Embedded Systems | 943–970 | E-1 |
| F | Interconnection Networks | 971–1092 | F-1 |
| G | Vector Processors in More Depth | 1093–1128 | G-1 |
| H | Hardware and Software for VLIW and EPIC | 1129–1174 | H-1 |
| I | Large-Scale Multiprocessors and Scientific Applications | 1175–1222 | I-1 |
| J | Computer Arithmetic | 1223–1298 | J-1 |
| K | Survey of Instruction Set Architectures | 1299–1377 | K-1 |
| L | Advanced Concepts on Address Translation | 1378–1378 | L-1 |
| M | Historical Perspectives and References | 1379–1475 | M-1 |
| references | References | 1476–1511 | R-1 |
| index | Index | 1512–1563 | I-1 |

## 小节书签

| 小节 | 英文标题 | 物理页 | 印刷页 |
|---|---|---:|---|
| front.open | Front matter — opening and contents | 1–5 | 无 |
| contents | Contents | 6–11 | v |
| acknowledgments | Acknowledgments | 12–16 | xi |
| 1.open | Fundamentals of Quantitative Design and Analysis — opening and contents | 17–18 | 无 |
| 1.1 | Introduction | 19–23 | 2 |
| 1.2 | Classes of Computers | 23–29 | 6 |
| 1.3 | Defining Computer Architecture | 29–36 | 12 |
| 1.4 | Trends in Technology | 37–41 | 20 |
| 1.5 | Trends in Power and Energy in Integrated Circuits | 41–49 | 24 |
| 1.6 | Trends in Cost | 49–59 | 32 |
| 1.7 | Dependability | 59–63 | 42 |
| 1.8 | Security | 63–64 | 46 |
| 1.9 | Measuring, Reporting, and Summarizing Performance | 64–74 | 47 |
| 1.10 | Quantitative Principles of Computer Design | 74–83 | 57 |
| 1.11 | Putting It All Together: Performance, Price, and Power | 83–86 | 66 |
| 1.12 | Fallacies and Pitfalls | 86–93 | 69 |
| 1.13 | Concluding Remarks | 93–96 | 76 |
| 1.14 | Historical Perspectives and References | 96–108 | 79 |
| 2.open | Memory Hierarchy Design — opening and contents | 109–110 | 无 |
| 2.1 | Introduction | 111–118 | 94 |
| 2.2 | Memory Technology and Optimizations | 118–128 | 101 |
| 2.3 | Ten Advanced Performance Optimizations for Memory Hierarchies | 128–152 | 111 |
| 2.4 | Virtual Memory and Protection | 152–156 | 135 |
| 2.5 | Cross-Cutting Issues: The Design of MemoryHierarchies | 156–158 | 139 |
| 2.6 | Putting It All Together: Memory Hierarchies in the ARM Cortex-A53 and Intel Core i9 12900 | 158–170 | 141 |
| 2.7 | Fallacies and Pitfalls | 169–172 | 152 |
| 2.8 | Concluding Remarks: Looking Ahead | 173–175 | 156 |
| 2.9 | Historical Perspectives and References | 175–190 | 158 |
| 3.open | Instruction-Level Parallelism and Its Exploitation — opening and contents | 191–192 | 无 |
| 3.1 | Introduction | 193–200 | 176 |
| 3.2 | Basic Compiler Techniques for Exposing ILP | 201–206 | 184 |
| 3.3 | Key ILP Concepts in Modern Superscalar Processors | 207–214 | 190 |
| 3.4 | Reducing Branch Costs with Advanced Branch Prediction | 215–231 | 198 |
| 3.5 | Overcoming Name Dependences with Register Renaming | 232–237 | 215 |
| 3.6 | Overcoming Data Hazards with Dynamic Scheduling | 238–246 | 221 |
| 3.7 | Overcoming Memory Dependences with Dynamic Disambiguation | 247–250 | 230 |
| 3.8 | Advanced Issues in Modern Superscalar Processors | 251–256 | 234 |
| 3.9 | Exploiting ILP Using Multiple Issue and Static Scheduling | 257–260 | 240 |
| 3.10 | Cross-Cutting Issues | 261–262 | 244 |
| 3.11 | Multithreading: Exploiting Thread-Level Parallelism to Improve Single Core Throughput | 263–269 | 246 |
| 3.12 | Microarchitecture Side-Channel Attacks | 270–272 | 253 |
| 3.13 | Putting It All Together: The Arm Cortex-A53 and the Intel Golden Cove Processors | 273–282 | 256 |
| 3.14 | Fallacies and Pitfalls | 283–289 | 266 |
| 3.15 | Concluding Remarks | 290–291 | 273 |
| 3.16 | Historical Perspective and References | 292–302 | 275 |
| 4.open | Data-Level Parallelism in Vector, SIMD, and GPU Architectures — opening and contents | 303–304 | 无 |
| 4.1 | Introduction | 305–306 | 288 |
| 4.2 | Vector Architecture | 306–326 | 289 |
| 4.3 | SIMD Instruction Set Extensions for Multimedia | 326–335 | 309 |
| 4.4 | Graphics Processing Units | 335–366 | 318 |
| 4.5 | Detecting and Enhancing Loop-Level Parallelism | 364–373 | 347 |
| 4.6 | Cross-Cutting Issues | 373–374 | 356 |
| 4.7 | Putting It All Together: Embedded Versus Server GPUs and Tesla Versus Core i7 | 374–383 | 357 |
| 4.8 | Fallacies and Pitfalls | 383–385 | 366 |
| 4.9 | Concluding Remarks | 385–386 | 368 |
| 4.10 | Historical Perspective and References | 386–394 | 369 |
| 5.open | Thread-Level Parallelism — opening and contents | 395–396 | 无 |
| 5.1 | Introduction | 397–405；405 页在 5.2 标题前结束 | 380 |
| 5.2 | Multiprocessor Cache Coherence | 405–409；409 页在 5.3 标题前结束 | 388 |
| 5.3 | Maintaining Cache Coherence with Snooping | 409–427；427 页在 5.4 标题前结束 | 392 |
| 5.4 | Maintaining Cache Coherence with Directories | 427–440；440 页在 5.5 标题前结束 | 410 |
| 5.5 | Synchronization: The Basics | 440–445；445 页在 5.6 标题前结束 | 423 |
| 5.6 | Models of Memory Consistency: An Introduction | 445–450；450 页在 5.7 标题前结束 | 428 |
| 5.7 | Cross-Cutting Issues | 450–453；453 页在 5.8 标题前结束（图 5.24 浮至标题后） | 433 |
| 5.8 | Putting It All Together: Multicore Processors and Their Performance | 453–460；460 页在 5.9 标题前结束 | 436 |
| 5.9 | Fallacies and Pitfalls | 460–466；466 页在 5.10 标题前结束 | 443 |
| 5.10 | The Future of Multicore Scaling | 466–469；469 页在 5.11 标题前结束 | 449 |
| 5.11 | Concluding Remarks | 469–470；470 页在 5.12 标题前结束 | 452 |
| 5.12 | Historical Perspectives and References | 470；与案例 1 共享物理页 | 453 |
| 5.case1 | Amr Zaky 案例研究 1 与习题 5.1–5.9 | 470–475；475 页在案例 2 标题前结束 | 453 |
| 5.case2 | Amr Zaky 案例研究 2 与习题 5.10–5.15 | 475–478；478 页在案例 3 标题前结束 | 458 |
| 5.case3 | Amr Zaky 案例研究 3 与习题 5.16–5.21 | 478–480；480 页在通用习题标题前结束 | 461 |
| 5.exercises | 通用习题 5.22–5.36 | 480–484 | 463 |
| 6.open | Warehouse-Scale Architectures for Utility Computing — opening and contents | 485–486 | 无 |
| 6.1 | Introduction | 487–492；492 页在 6.2 标题前结束 | 470 |
| 6.2 | Cloud Computing: The Return of Utility Computing | 492–501；501 页在 6.3 标题前结束 | 475 |
| 6.3 | Hardware Support for Virtualization | 501–513；513 页在 6.4 标题前结束 | 484 |
| 6.4 | Computer Architecture of Warehouse-Scale Computers | 513–534；534 页在 6.5 标题前结束 | 496 |
| 6.5 | The Architecture of High-Performance I/O Devices | 534–541；541 页在 6.6 标题前结束 | 517 |
| 6.6 | WSC Power Distribution and Cooling | 541–548；541 页在 6.5 正文后开始，548 页在 6.7 标题前结束 | 524 |
| 6.7 | The Cost and Efficiency of Warehouse-scale Computing | 548–557；557 页在 6.8 标题前结束 | 531 |
| 6.8 | Putting It All Together: Custom Silicon in the AWS Cloud | 557–570；557 页在 6.7 正文后开始，570 页在 6.9a 标题前结束 | 540 |
| 6.9a | Fallacies and Pitfalls | 570–574；570 页在 6.8 正文后开始，574 页在 6.9b 标题前结束 | 553 |
| 6.9b | Concluding Remarks | 574–575；575 页在 6.10 标题前结束 | 557 |
| 6.10 | Historical Perspectives and References | 575–600 | 558 |
| 7.open | Domain-Specific Architectures — opening and contents | 601–602 | 无 |
| 7.1 | Introduction | 603–605；605 页在 7.2 标题前结束 | 586 |
| 7.2 | Guidelines for DSAs | 605–608；607 页在 7.3 标题前结束，图 7.3 浮至 608 页 | 588 |
| 7.3 | Example Domain: Deep Neural Networks | 607–619；619 页在 7.4 标题前结束 | 590 |
| 7.3a | Example Domain: Deep Neural Networks — first physical-page segment | 607–609；609 页在下一段开始前结束 | 590 |
| 7.3b | Example Domain: Deep Neural Networks — second physical-page segment | 609–611；609 页从人工神经元群段落开始 | 592 |
| 7.3c | Example Domain: Deep Neural Networks — third physical-page segment | 612–613；612 页图 7.5，613 页图 7.6 | 595 |
| 7.3d | Example Domain: Deep Neural Networks — fourth physical-page segment | 614–616；图 7.7–7.8、CNN 公式、RNN 与 Transformer | 597 |
| 7.3e | Example Domain: Deep Neural Networks — final physical-page segment | 617–618；图 7.9–7.10、批次与量化 | 600 |
| 7.3f | Example Domain: Deep Neural Networks — summary and shared boundary page | 619；在 7.4 标题前结束 | 602 |
| 7.4 | Google’s Tensor Processing Unit v4 and v4 lite, Data Center DNN Accelerators | 619–626；626 页在 7.5 标题前结束 | 602 |
| 7.4a | Google TPU v4 and v4 lite — first physical-page segment | 619–621；619 页在 7.3 小结后开始 | 602 |
| 7.4b | Google TPU v4 and v4 lite — systolic array and die floor plan | 622–623；图 7.13–7.14 | 605 |
| 7.4c | Google TPU v4 and v4 lite — ISA and design summary | 624–626；626 页在 7.5 标题前结束 | 607 |
| 7.5 | The NVIDIA A100 and T4 GPUs, Graphics, and DNN Accelerators for the Data Center | 626–633；633 页在 7.6 标题前结束 | 609 |
| 7.5a | NVIDIA A100 and T4 — opening and Volta tensor core | 626–628；626 页在 7.4 结束后开始 | 609 |
| 7.5b | NVIDIA A100 and T4 — Tensor Core precision and sparsity | 628–630；图 7.16–7.17 | 611 |
| 7.5c | NVIDIA A100 and T4 — specifications and design summary | 631–633；图 7.18–7.20，633 页在 7.6 标题前结束 | 614 |
| 7.6 | Graphcore IPU Bow, a Data Center Accelerator for Training | 633–635；635 页在 7.7 标题前结束 | 616 |
| 7.7 | The Samsung Neural Processing Unit (NPU), a Smartphone Inference Accelerator | 635–638；638 页在 7.8 标题前结束 | 618 |
| 7.8 | Cross-Cutting Issues | 638–642；642 页在 7.9 标题前结束 | 621 |
| 7.9 | Putting It All Together: Comparing DNN Accelerators | 642–646；646 页在 7.10 标题前结束 | 625 |
| 7.10 | Fallacies and Pitfalls | 646–649；649 页在 7.11 标题前结束 | 629 |
| 7.11 | Concluding Remarks | 649–649 | 632 |
| 7.12 | Historical Perspectives and References | 650–666 | 633 |
| 7.12a | Matrix Multiplication case study and exercises | 650–654；654 页在案例 2 标题前结束 | 633 |
| 7.12b | Neural Network Layers case study and exercises | 654–659；659 页在案例 3 标题前结束 | 637 |
| 7.12c | Numerical Representations case study and exercises | 659–662；662 页在案例 4 标题前结束 | 642 |
| 7.12d | Speeds, Feeds, and Scale case study and exercises | 662–665；665 页在参考文献标题前结束 | 645 |
| 7.12e | Chapter Seven references | 665–666 | 648 |
| A.open | Instruction Set Principles — opening and contents | 667–668 | 无 |
| A.1 | Introduction | 669–670 | A-2 |
| A.2 | Classifying Instruction Set Architectures | 670–673 | A-3 |
| A.3 | Memory Addressing | 674–680 | A-7 |
| A.4 | Type and Size of Operands | 680–682 | A-13 |
| A.5 | Operations in the Instruction Set | 682–683 | A-15 |
| A.6 | Instructions for Control Flow | 683–688 | A-16 |
| A.7 | Encoding an Instruction Set | 688–691 | A-21 |
| A.8 | Cross-Cutting Issues: The Role of Compilers | 691–700 | A-24 |
| A.9 | Putting It All Together: The RISC-V Architecture | 700–709；709 页在 A.10 标题前结束 | A-33 |
| A.10 | Fallacies and Pitfalls | 709–713；713 页在 A.11 标题前结束 | A-42 |
| A.11 | Concluding Remarks | 713–714；714 页在 A.12 标题前结束 | A-46 |
| A.12 | Historical Perspective and References | 714–722 | A-47 |
| B.open | Review of Memory Hierarchy — opening and contents | 723–724 | 无 |
| B.1 | Introduction | 725–737 | B-2 |
| B.2 | Cache Performance | 738–744 | B-15 |
| B.3 | Six Basic Cache Optimizations | 745–763 | B-22 |
| B.4 | Virtual Memory | 764–772 | B-41 |
| B.5 | Protection and Examples of Virtual Memory | 773–780 | B-50 |
| B.6 | Fallacies and Pitfalls | 781–782 | B-58 |
| B.7 | Concluding Remarks | 783–783 | B-60 |
| B.8 | Historical Perspective and References | 783–792 | B-60 |
| C.open | Pipelining: Basic and Intermediate Concepts — opening and contents | 793–794 | 无 |
| C.1 | Introduction | 795–802 | C-2 |
| C.2 | The Major Hurdle of Pipelining—Pipeline Hazards | 803–819 | C-10 |
| C.3 | How Is Pipelining Implemented? | 820–831 | C-27 |
| C.4 | What Makes Pipelining Hard to Implement? | 832–838 | C-39 |
| C.5 | Extending the RISC V Integer Pipeline to Handle Multicycle Operations | 839–848 | C-46 |
| C.6 | Putting It All Together: The MIPS R4000 Pipeline | 849–858 | C-56 |
| C.7 | Cross-Cutting Issues | 859–863 | C-66 |
| C.8 | Fallacies and Pitfalls | 864–864 | C-71 |
| C.9 | Concluding Remarks | 865–865 | C-72 |
| C.10 | Historical Perspective and References | 865–872 | C-72 |
| D.open | Storage Systems — opening and contents | 873–874 | 无 |
| D.1 | Introduction | 875–875 | D-2 |
| D.2 | Advanced Topics in Disk Storage | 875–882 | D-2 |
| D.3 | Definition and Examples of Real Faults and Failures | 883–887 | D-10 |
| D.4 | I/O Performance, Reliability Measures, and Benchmarks | 888–895 | D-15 |
| D.5 | A Little Queuing Theory | 896–906 | D-23 |
| D.6 | Crosscutting Issues Point-to-Point Links and Switches Replacing Buses | 907–908 | D-34 |
| D.7 | Designing and Evaluating an I/O System—The Internet Archive Cluster | 909–914 | D-36 |
| D.8 | Putting It All Together: NetApp FAS6000 Filer | 915–916 | D-42 |
| D.9 | Fallacies and Pitfalls | 917–919 | D-44 |
| D.10 | Concluding Remarks | 920–921 | D-47 |
| D.11 | Historical Perspective and References | 922–942 | D-49 |
| E.open | Embedded Systems — opening and contents | 943–944 | 无 |
| E.1 | Introduction | 945–947 | E-2 |
| E.2 | Signal Processing and Embedded Applications: The Digital Signal Processor | 948–953 | E-5 |
| E.3 | Embedded Benchmarks | 954–955 | E-11 |
| E.4 | Embedded Multiprocessors | 956–957 | E-13 |
| E.5 | Case Study: The Emotion Engine of the Sony PlayStation 2 | 958–961 | E-15 |
| E.6 | Case Study: Sanyo VPC-SX500 Digital Camera | 962–962 | E-19 |
| E.7 | Case Study: Inside a Cell Phone | 963–968 | E-20 |
| E.8 | Concluding Remarks | 969–970 | E-26 |
| F.open | Interconnection Networks — opening and contents | 971–972 | 无 |
| F.1 | Introduction | 973–976 | F-2 |
| F.2 | Interconnecting Two Devices | 977–991 | F-6 |
| F.3 | Connecting More than Two Devices | 992–1000 | F-21 |
| F.4 | Network Topology | 1001–1015 | F-30 |
| F.5 | Network Routing, Arbitration, and Switching | 1016–1027 | F-45 |
| F.6 | Switch Microarchitecture | 1028–1038 | F-57 |
| F.7 | Practical Issues for Commercial Interconnection Networks | 1039–1045 | F-68 |
| F.8 | Examples of Interconnection Networks | 1046–1057 | F-75 |
| F.9 | Internetworking | 1058–1059 | F-87 |
| F.10 | Crosscutting Issues for Interconnection Networks | 1060–1064 | F-89 |
| F.11 | Fallacies and Pitfalls | 1065–1071 | F-94 |
| F.12 | Concluding Remarks | 1072–1073 | F-101 |
| F.13 | Historical Perspective and References | 1074–1092 | F-103 |
| G.open | Vector Processors in More Depth — opening and contents | 1093–1094 | 无 |
| G.1 | Introduction | 1095–1095 | G-2 |
| G.2 | Vector Performance in More Depth | 1095–1101 | G-2 |
| G.3 | Vector Memory Systems in More Depth | 1102–1103 | G-9 |
| G.4 | Enhancing Vector Performance | 1104–1106 | G-11 |
| G.5 | Effectiveness of Compiler Vectorization | 1107–1107 | G-14 |
| G.6 | Putting It All Together: Performance of Vector Processors | 1108–1113 | G-15 |
| G.7 | A Modern Vector Supercomputer: The Cray X1 | 1114–1117 | G-21 |
| G.8 | Concluding Remarks | 1118–1118 | G-25 |
| G.9 | Historical Perspective and References | 1119–1128 | G-26 |
| H.open | Hardware and Software for VLIW and EPIC — opening and contents | 1129–1130 | 无 |
| H.1 | Introduction: Exploiting Instruction-Level Parallelism Statically | 1131–1131 | H-2 |
| H.2 | Detecting and Enhancing Loop-Level Parallelism | 1131–1140 | H-2 |
| H.3 | Scheduling and Structuring Code for Parallelism | 1141–1151 | H-12 |
| H.4 | Hardware Support for Exposing Parallelism: Predicated Instructions | 1152–1155 | H-23 |
| H.5 | Hardware Support for Compiler Speculation | 1156–1160 | H-27 |
| H.6 | The Intel IA-64 Architecture and Itanium Processor | 1161–1171 | H-32 |
| H.7 | Concluding Remarks | 1172–1174 | H-43 |
| I.open | Large-Scale Multiprocessors and Scientific Applications — opening and contents | 1175–1176 | 无 |
| I.1 | Introduction | 1177–1177 | I-2 |
| I.2 | Interprocessor Communication: The Critical Performance Issue | 1178–1180 | I-3 |
| I.3 | Characteristics of Scientific Applications | 1181–1186 | I-6 |
| I.4 | Synchronization: Scaling Up | 1187–1195 | I-12 |
| I.5 | Performance of Scientific Applications on Shared-Memory Multiprocessors | 1196–1204 | I-21 |
| I.6 | Performance Measurement of Parallel Processors with Scientific Applications | 1205–1208 | I-30 |
| I.7 | Implementing Cache Coherence | 1209–1215 | I-34 |
| I.8 | The Custom Cluster Approach: Blue Gene/L | 1216–1218 | I-41 |
| I.9 | Concluding Remarks | 1219–1222 | I-44 |
| J.open | Computer Arithmetic — opening and contents | 1223–1224 | 无 |
| J.1 | Introduction | 1225–1225 | J-2 |
| J.2 | Basic Techniques of Integer Arithmetic | 1225–1235 | J-2 |
| J.3 | Floating Point | 1236–1239 | J-13 |
| J.4 | Floating-Point Multiplication | 1240–1244 | J-17 |
| J.5 | Floating-Point Addition | 1245–1250 | J-22 |
| J.6 | Division and Remainder | 1251–1255 | J-28 |
| J.7 | More on Floating-Point Arithmetic | 1256–1260 | J-33 |
| J.8 | Speeding Up Integer Addition | 1261–1267 | J-38 |
| J.9 | Speeding Up Integer Multiplication and Division | 1268–1279 | J-45 |
| J.10 | Putting It All Together | 1280–1285 | J-57 |
| J.11 | Fallacies and Pitfalls | 1286–1286 | J-63 |
| J.12 | Historical Perspective and References | 1286–1298 | J-63 |
| K.open | Survey of Instruction Set Architectures — opening and contents | 1299–1300 | 无 |
| K.1 | Introduction | 1301–1301 | K-2 |
| K.2 | A Survey of RISC Architectures for Desktop, Server,and Embedded Computers | 1302–1328 | K-3 |
| K.3 | The Intel 80x86 | 1329–1348 | K-30 |
| K.4 | The VAX Architecture | 1349–1368 | K-50 |
| K.5 | The IBM 360/370 Architecture for Mainframe Computers | 1369–1372 | K-70 |
| K.6 | Historical Perspective and References | 1373–1377 | K-74 |
| M.open | Historical Perspectives and References — opening and contents | 1379–1380 | 无 |
| M.1 | Introduction | 1381–1381 | M-2 |
| M.2 | The Early Development of Computers (Chapter 1) | 1381–1387 | M-2 |
| M.3 | The Development of Memory Hierarchy and Protection (Chapter 2 and Appendix B) | 1388–1395 | M-9 |
| M.4 | The Evolution of Instruction Sets (Appendices A, J, and K) | 1396–1406 | M-17 |
| M.5 | The Development of Pipelining and Instruction-Level Parallelism (Chapter 3 and Appendices C and H) | 1407–1424 | M-28 |
| M.6 | The Development of SIMD Supercomputers, Vector Computers, Multimedia SIMD Instruction Extensions, and Graphical Processor Units (Chapter 4) | 1425–1435 | M-46 |
| M.7 | The History of Multiprocessors and Parallel Processing (Chapter 5 and Appendices F, G, and I) | 1436–1454 | M-57 |
| M.8 | The Development of Clusters (Chapter 6) | 1455–1460 | M-76 |
| M.9 | Historical Perspectives and References | 1461–1465 | M-82 |
| M.10 | The History of Magnetic Storage, RAID, and I/O Buses (Appendix D) | 1466–1475 | M-87 |

## 章内目录补充项（书签未列）

这些条目位于上述最后小节的页段内；章审计时逐项核对。

| 部分 | 条目 | 印刷起页 | 物理页 |
|---|---|---|---:|
| 1 | Case Studies and Exercises | 79 | 96 |
| 1 | Reference | 91 | 108 |
| 2 | Case Studies and Exercises | 158 | 175 |
| 3 | Case Studies and Exercises | 275 | 292 |
| 3 | Additional References | 284 | 301 |
| 4 | Case Study and Exercises | 369 | 386 |
| 4 | References | 376 | 393 |
| 5 | Case Studies and Exercises | 453 | 470 |
| 6 | Case Studies and Exercises | 558 | 575 |
| 6 | References | 581 | 598 |
| 7 | Case Studies and Exercises | 633 | 650 |
| 7 | References | 648 | 665 |
| A | Exercises | A-47 | 714 |
| B | Exercises | B-60 | 783 |
| C | Updated Exercises | C-72 | 865 |
| D | Case Studies with Exercises | D-49 | 922 |
| F | Exercises | F-110 | 1081 |
| F | References | F-117 | 1088 |
| G | Exercises | G-28 | 1121 |
| G | References | G-33 | 1126 |
| H | Reference | H-44 | 1173 |
| J | Exercises | J-66 | 1289 |

附录 L 仅有在线正文地址。

目录与 PDF 的已知差异见 `pdf-findings.md`。
