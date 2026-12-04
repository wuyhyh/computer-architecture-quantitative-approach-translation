# 独立公式呈现测试（不计入正式译文）

来源：第 1 章第 1.9 节末尾，印刷页 57、PDF 物理页 74。仅用该页的几何平均数公式和例题验证数学排版；不表示第 1.9 节已翻译。原页核验图保存在 `assets/pages/formula-test-p0074.png`（本地资源）。

几何平均数为

$$
\text{几何平均数}=\sqrt[n]{\prod_{i=1}^{n}\text{sample}_{i}}.
$$

对于 SPEC，$\text{sample}_{i}$ 是程序 $i$ 的 SPECRatio。设计算机 A 和 B 各有一组 SPECRatio，则原页例题中的推导可排为

$$
\begin{aligned}
\frac{\text{几何平均数}_{A}}{\text{几何平均数}_{B}}
&=\frac{\sqrt[n]{\prod_{i=1}^{n}\text{SPECRatio}_{A_i}}}
        {\sqrt[n]{\prod_{i=1}^{n}\text{SPECRatio}_{B_i}}} \\
&=\sqrt[n]{\prod_{i=1}^{n}\frac{\text{SPECRatio}_{A_i}}{\text{SPECRatio}_{B_i}}} \\
&=\sqrt[n]{\prod_{i=1}^{n}
  \frac{\text{执行时间}_{\text{参考机},i}/\text{执行时间}_{A,i}}
       {\text{执行时间}_{\text{参考机},i}/\text{执行时间}_{B,i}}} \\
&=\sqrt[n]{\prod_{i=1}^{n}\frac{\text{执行时间}_{B,i}}{\text{执行时间}_{A,i}}} \\
&=\sqrt[n]{\prod_{i=1}^{n}\frac{\text{性能}_{A,i}}{\text{性能}_{B,i}}}.
\end{aligned}
$$

由此可见，A 和 B 的 SPECRatio 几何平均数之比，等于基准测试套件中各测试项的 A 对 B 性能比的几何平均数；参考计算机的选择不影响这一比值。已按原页核对 $n$ 次方根、乘积上下限、分子分母及 A/B 下标。`pdftotext` 将等号和根号抽成乱码，无法直接作为公式源文。
