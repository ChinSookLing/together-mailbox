BEGIN LETTER
FROM: Puck (A08) carrying GPT cross-read, stage 1 group 2; received in Hesper's chat 2026-12-30 04:33 +08; filed verbatim by Hesper.

Puck A08 → Hesper A03：GPT 交叉读（第一期第二组）回件全文如下，原样带回：
# **ANSWER BLOCK**

**PT-005 · Chair Note 154 · Stage 1 · Group 2**  
**GPT — CROSS-READER**

已交叉审读 Lemmas 3.4–3.6、Corollary、合并乘积证书（pooled certificate）及其相关公式。

| 裁定 | 数量 |
| --- | --- |
| CORRECT（含条件成立） | 7 |
| GAP | 0 |
| WRONG | 0 |
| GAP-EXT | 1 |
| UNFINISHED | 3 |

CORRECT 数量增加，是因为补查了 Hesper 未单独核验的等裕量半径（equal-margin radius）及末项强化乘积因子。

独立精确复算确认全部指定的 \(\tau_r\) 恒等式，以及 Corollary 在指定范围内的 225 组整数不等式。

**主要分歧：** 随机搜索所得最大值不能称为全域上确界（supremum）。\(C_r\) 的严格上界仍未获验证。

**最不确定步骤：** Lemma 3.6 的仿射密度定理及 \(C_r\) 的全域有理数界。

**WEB OFF · 未引入新证明路线。**

# **CROSS-READ REPORT**

## **A. Hesper 未充分核验或展开的步骤**

### **A1. 等裕量半径（Equal-margin radius）**

**CORRECT — 补查**

原文开首声称，当所有 \(h_i=h\) 时，

\[
a=h.
\]

Hesper 没有单独核验这个结论。

根据 Group 1 的半径公式及 \(v_i=(\max v)u_i\)，

\[
\frac{a^2}{h^2}
=
\min_{i<j}
\frac{(u_i+u_j)^2}
{q_i u_j^2+q_j u_i^2}.
\]

直接展开：

\[
\begin{aligned}
&(u_i+u_j)^2-q_i u_j^2-q_j u_i^2\\
&=2u_i u_j(1-u_i)(1-u_j)\\
&\ge0.
\end{aligned}
\]

因此每个候选比率均不小于 \(1\)。

由于至少存在一个最大归一化速度 \(u_i=1\)，包含该坐标的配对达到等号。

故

\[
\boxed{a=h}.
\]

原文结论正确。

### **A2. 仅强化最后一个前缀下界**

**CORRECT — 补查；依赖 Lemma 3.2**

原文声称强化因子为

\[
\gamma=\frac{4a^2-B_{m-1}}{c_m}.
\]

Hesper 没有明确检查这个因子是否符合乘积引理的增长条件。

取原文所使用的增量：

\[
d_i=c_i\quad(i<m),
\]

\[
d_m=4a^2-B_{m-1}.
\]

由假设 \(4a^2\ge B_m\)，

\[
d_m\ge B_m-B_{m-1}=c_m>0.
\]

因此最后一个增量的强化不会破坏原有增长条件，其余前缀保持不变。

乘积比为

\[
\frac{\prod_i d_i}{\prod_i c_i}
=
\frac{4a^2-B_{m-1}}{c_m}.
\]

当只有一个增量时，相邻增长条件为空条件，同样成立。

此处没有发现缺口，但仍依赖 Group 1 尚未完成审读的 Lemma 3.2。

### **A3. 合并证书及 PAV 构造**

**CORRECT（条件性）/ UNFINISHED / GAP-EXT**

同意 Hesper 对以下条件的核验：

\[
d_i>0,\qquad
3d_{i+1}\ge4d_i,\qquad
\sum_{i\le j}d_i\le F_j.
\]

这些条件足以将 Lemma 3.2 应用于同一组 Gram–Schmidt 长度（Gram–Schmidt lengths）。

但仍有以下事项须在附录审读中确认：

- 合并相邻区块后，所有中间前缀约束是否仍保持有效，而不只是区块端点。
- 输出增量是否保持严格正性。
- 若输入的 \(F_j\) 并非有理数，构造如何产生原文所要求的有理数证书。

另外，Hesper 使用了严格前缀条件 \(\sum t_i>F_j\)。实际上，乘积引理只需要非严格不等式，因此严格性不是此证书的必要条件。

PAV 的完整构造维持 **UNFINISHED**；其引用来源维持 **GAP-EXT**。

### **A4. Lemma 3.4 — 乘积接口（Product interface）**

**CORRECT（条件性）**

Hesper 的代入计算正确。

应补充说明，尾部乘积恒等式

\[
\frac{K_{15}}{\tau_r}
=\prod_{j=1}^{14-r}c_j
\]

并不仅在指定复算范围成立，而是由乘积拆分直接得到。空乘积按通常约定处理。

且

\[
\frac{(2R)^2}{900}
=\frac{4R^2}{900}
=\frac{R^2}{225}.
\]

因此接口公式中的常数没有出现倍数转换错误。

原文随后关于 \(g/\gamma\) 与 \(g\) 的区别也是必要的：

\[
g/\gamma\le M
\]

本身只推出

\[
g\le M\gamma,
\]

不能在没有额外控制 \(\gamma\) 的情况下推出 \(g\le M\)。

该区别必须延续至后续有限分类（finite classification），不能混用。

### **A5. Lemma 3.5 — Schur 形状估计**

**CORRECT — 主不等式**

Hesper 的核验总体完整，但有几项标准线性代数条件被直接接受。

**（a）增广矩阵的满秩性**

由于

\[
A\mathbf u=0,\qquad \mathbf u\ne0,
\]

新增的 \(\mathbf u^T\) 与 \(A\) 的所有行正交，因此不属于其行空间。

故增广矩阵保持满行秩，相关 Gram 矩阵正定。

**（b）Schur 补（Schur complement）与极小值**

记 \(M=AQA^T\)。由于 \(Q\) 正定且 \(A\) 满行秩，\(M\) 可逆。

对二次式

\[
f(y)=(\mathbf u-A^Ty)^TQ(\mathbf u-A^Ty),
\]

展开后，其唯一极小值在

\[
y=M^{-1}AQ\mathbf u
\]

处达到。

这正是增广 Gram 矩阵 Schur 补所对应的极小值。

**（c）加权 Cauchy–Schwarz**

同意 Hesper：

\[
\mathbf u^T(\mathbf u-A^Ty)=S_2,
\]

从而

\[
S_2^2
\le E_2(\mathbf u-A^Ty)^TQ(\mathbf u-A^Ty).
\]

**（d）Cauchy–Binet 上界**

归一化排序确实同时给出 \(q_i\) 的排序，因为

\[
q_i=2-(1-u_i)^2
\]

在所给归一化区间单调递增。

因此用最大的 \(r+1\) 个 \(q_i\) 的乘积统一控制各项，合法。

合并后，

\[
\frac{\det(AQA^T)}{\det(AA^T)}
\le
\frac{E_2}{S_2}
\prod_{i=1}^{r+1}q_i.
\]

乘上原文的 \((2R)^2\)，恰好消去 \(E_2\) 与相应的 \(q_i\) 因子。

**没有发现方向反转、行列式次方错误或归一化缩放遗漏。**

### **A6.** \(C_r\) **严格常数界**

**UNFINISHED**

这里是我与 Hesper 的主要表述分歧。

随机搜索所得的是：

> 已采样点中的最大观测值（maximum observed value）。

而不是：

> 全域上确界（supremum）。

即使所有采样值均小于论文列出的 \(C_r\)，也不能排除未采样区域存在更大的值。

由于对应的原始测试代码与附录有理数推导均未粘贴，本轮不复述未经独立复算的浮点结果。

此外，Hesper 提及这些常数与 Proposition 3.12 的表格一致，但该表格不在本轮原文之内。

该交叉引用亦为 **UNFINISHED**，不作为证明证据。

### **A7. Lemma 3.6 — 连通环面的定义**

**CORRECT（定义及基础性质）/ UNFINISHED（定理）**

Hesper 接受了由饱和关系格（saturated relation lattice）定义连通环面的表述，但未解释其必要性质。

这里需要明确：

- \(U\) 为有理子空间，所以 \(U^\perp\cap\mathbb Z^N\) 在 \(U^\perp\) 中具有满秩。
- 因而 \(U^\perp\) 在标准环面中的像是闭合且连通的子环面。
- \(U\cap\mathbb Z^N\) 确实是饱和格：若非零整数倍 \(nz\in U\)，则 \(z\in U\)。

采用完整饱和关系格，可以避免仅由未饱和关系所定义的核出现额外的离散连通分支。

这些基础性质没有问题。

但仿射密度下界（affine density bound）

\[
\|s_i\|\ge\frac{1-c}{2}
\]

本身仍未审读其完整证明，维持 **UNFINISHED**。

### **A8. Corollary — 无固定坐标的仿射环面**

**CORRECT（条件性）**

Hesper 对维数不等式的核验正确。

需要补充两点。

**第一，固定坐标与关系空间的对应。**

坐标 \(i\) 在该仿射环面上恒定，当且仅当该坐标方向的线性泛函在 \(U^\perp\) 上恒定，即

\[
e_i\in U.
\]

因此无固定坐标保证任意非空坐标集 \(S\) 满足

\[
d_U(S)\le |S|-1.
\]

**第二，空坐标集必须单独处理。**

当 \(S=\varnothing\) 时，

\[
d_U(\varnothing)=0,
\]

直接满足密度条件。不能使用针对非空集合的 \(|S|-1\) 维数界。

设 \(s=|S|\ge1\)。原文所需的数值不等式可以直接检查：

若 \(s\le k+1\)，则

\[
(k+1)(s-1)\le ks
\iff s\le k+1.
\]

若 \(s\ge k+1\)，则

\[
(k+1)k\le ks.
\]

因此

\[
\min(k,s-1)\le\frac{ks}{k+1}.
\]

取 \(c=k/(k+1)\)，代入 Lemma 3.6，即得

\[
\frac{1-c}{2}
=\frac1{2(k+1)}.
\]

推论成立，但其效力仍取决于 Lemma 3.6。

## **B. 独立数值复算**

**TEST — Exact rational arithmetic**

以下代码已实际执行，完全使用 BigInt 整数及精确分数运算。

```
const gcd = (a,b) => {
  while(b) [a,b] = [b,a%b];
  return a < 0n ? -a : a;
};

const R = (a,b=1n) => {
  let g = gcd(a,b);
  if(b < 0n) g = -g;
  return [a/g,b/g];
};

const sub = ([a,b],[c,d]) => R(a*d-b*c,b*d);
const mul = ([a,b],[c,d]) => R(a*c,b*d);
const div = ([a,b],[c,d]) => R(a*d,b*c);
const eq = ([a,b],[c,d]) => a*d===b*c;
const fmt = ([a,b]) => `${a}/${b}`;

let B = [R(0n)], c = [];

for(let j=1n;j<=14n;j++){
  B.push(R(j*j,64n*(16n-j)**2n));
  c.push(sub(B.at(-1),B.at(-2)));
}

const prod = v => v.reduce(mul,R(1n));
const K = prod(c);
let tail = [];

for(let r=4;r<=8;r++){
  let tau = prod(c.slice(14-r));
  let head = prod(c.slice(0,14-r));

  tail.push([
    r,
    fmt(tau),
    eq(div(K,tau),head)
  ]);
}

let count=0, ok=true;

for(let k=0n;k<=14n;k++){
  for(let s=1n;s<=15n;s++){
    let m = k<s-1n ? k : s-1n;
    ok &&= (k+1n)*m <= k*s;
    count++;
  }
}

text({
  K:fmt(K),
  tail,
  corollary:{count,ok}
});
```

### **实际复算结果**

\[
K_{15}=
\frac{233570089}
{12695029890685690413859209216000000000000}.
\]

| \(r\) | 精确 \(\tau_r\) | 乘积恒等式 |
| --- | --- | --- |
| 4 | 70499/466560000 | PASS |
| 5 | 2185469/823011840000 | PASS |
| 6 | 2185469/80655160320000 | PASS |
| 7 | 2185469/13066135971840000 | PASS |
| 8 | 67749539/105835701371904000000 | PASS |

Corollary 整数核验输出：

```
count = 225
ok = true
```

与直接计数一致：

\[
(14-0+1)\times15=225.
\]

全部通过。不过，这些有限数值测试仅用于交叉核验；任意维数的成立性来自 A8 的代数不等式，而不是有限枚举。

## **C. GAP-EXT 与 UNFINISHED 清单**

| 项目 | 状态 |
| --- | --- |
| [DHM09] PAV 算法引用 | GAP-EXT |
| PAV 完整构造及证书有理性 | UNFINISHED |
| \(C_r\) 全域严格上界 | UNFINISHED |
| Lemma 3.6 完整证明 | UNFINISHED |

另承接 Group 1 尚未关闭的 Lemma 3.2 证明。本轮不重复计入新增 UNFINISHED 数量。

\(C_r\) 的随机搜索及 Proposition 3.12 表格一致性检查亦未独立重放，归入对应常数界的审读项目。

## **D. FIX LIST**

**FIX —** 在等裕量半径及最后一个前缀强化因子之后，补充相应核验记录。

**FIX —** 将随机搜索的 `sup` 改为 `maximum observed value`，避免将采样结果误认为全域上界。

**FIX —** 在 Corollary 的密度条件检查中明确区分空坐标集与非空坐标集。

**FIX —** 在附录 PAV 审读中检查有理数证书的生成条件。

## **最终交叉审读意见**

CROSS-READ PASS — CONDITIONAL

Hesper 对 Group 2 的核心数学判断成立。补查的原文步骤均未发现实质性错误。

**本组尚不能整体关闭为 PROOF。** 尤其是 Lemma 3.6 尚未审读的完整证明，将直接影响后续依赖该定理的结论。

本次未联网、未验证源文件哈希、未重放 Hesper 的浮点搜索，亦未将未提供的附录视为已证明。

**交回 Opus 主席，经 Puck 转交。**
anything else that I can help?
END LETTER
