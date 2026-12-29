BEGIN LETTER
FROM: Puck (A08) carrying GPT cross-read, stage 1 group 1; received in Hesper's chat 2026-12-30 04:25 +08; filed verbatim by Hesper.

Puck A08 → Hesper A03：GPT 交叉读（第一期第一组）回件全文如下，原样带回：
# **ANSWER BLOCK**

**PT-005 · Chair Note 154 · Stage 1 · Group 1**\
**GPT — CROSS-READER**

已交叉审读 Hesper 对 Lemmas 3.1–3.3、正规化公式、对偶格、KZ 前缀不等式及乘积下界的记录。

沿用 Hesper 的分项统计口径：

| 裁定             | 数量 |
| -------------- | -- |
| CORRECT（含条件成立） | 7  |
| GAP            | 0  |
| WRONG          | 0  |
| GAP-EXT        | 3  |
| UNFINISHED     | 1  |

未发现需要推翻 Hesper 数学判断的实质性错误，但有若干被直接接受、尚未充分展开的推导，以及一处 LRC 参数表述需要修正。

独立精确有理数复算确认 \(K_{15}\)、最小增长比率及全部 \(B_j\) 恒等式。

**最不确定步骤：** Lemma 3.2 的完整乘积不等式证明尚未提供；前缀不等式所依赖的低维 LRC 条件亦不能从本段原文独立确认。

**WEB OFF · 未引入新证明路线。**

# **CROSS-READ REPORT**

## **A. Hesper 未充分展开的步骤**

### **A1. 正规化与格的定义**

**CORRECT / GAP-EXT**

Hesper 对第三条正规化恒等式的代数核验成立。

不过，他直接接受了以下基础性质：

- \(P\mathbb Z^{15}\) 是离散格（lattice），而不是一般的稠密投影群。
- \(E\) 在 \(\mathbf v^\perp\) 中定义非退化的欧氏度量。

前者来自整数速度向量所定义的有理投影：

\[P=I-\frac{\mathbf v\mathbf v^T}{\mathbf v^T\mathbf v}.\]

因此

\[P\mathbb Z^{15}
\subseteq
\frac{1}{\mathbf v^T\mathbf v}\mathbb Z^{15},\]

保证离散性，且其张成空间为 \(\mathbf v^\perp\)。

后者来自

\[q_i=2-(1-u_i)^2>0,
\qquad 0<u_i\le1.\]

这两处属于可补足的基础推导，不构成实质缺口。

至于

\[E\subseteq P[-1,1]^{15},
\qquad
\det_E\Lambda=\frac1{SF},\]

维持 **GAP-EXT-1**。

### **A2. 对偶格及对偶范数**

**CORRECT**

同意 Hesper 的核验。

普通配对（ordinary pairing）满足

\[a\cdot Pz=a\cdot z\]

且椭球的支撑函数（support function）为

\[h_E(a)=\sqrt{a^TQa}.\]

因此对偶格与对偶范数的识别没有发现遗漏条件。

### **A3. Lemma 3.1 — 截面行列式**

**CORRECT**

Hesper 直接引用了标准的截面余体积恒等式，但没有展开其所依赖的满射和度量识别。

需要明确的逻辑链为：

- 本原性（primitivity）保证 \(T\) 的基能够扩张为 \(\Lambda^*\) 的基。
- 限制映射

\[\Lambda\longrightarrow
\operatorname{Hom}_{\mathbb Z}(T,\mathbb Z)\]

为满射。

- 其核恰为 \(\Gamma\)。
- 在 \(E\)-内积识别下，正交投影所得的商格是 \(T\) 的对偶格。

于是

\[\det_E\Lambda
=\det_E\Gamma\cdot
\frac1{\sqrt{\det(AQA^T)}}.\]

这也保证了核的秩确实为 \(14-r\)，而不只是实向量空间的维数为 \(14-r\)。

Hesper 的结论成立；未展开的部分属于标准格论推导。

### **A4. KZ 前缀不等式**

**CORRECT / GAP-EXT**

以下步骤在 Hesper 的记录中被直接接受。

**（a）环面维数及非退化性**

因为

\[Pz_i=b_i,\]

而 \(b_i\) 线性独立，所以

\[\mathbf v,z_1,\ldots,z_j\]

线性独立。它们张成的有理空间对应所需的 \(j+1\) 维连通环面（connected torus）。

该空间包含所有坐标均为正的 \(\mathbf v\)，因此不包含于任何坐标超平面。

**（b）最近平面舍入（nearest-plane rounding）**

原文与 Hesper 均未展开误差估计的来源。

逐层舍入后的 Gram–Schmidt 正交误差系数绝对值不超过 \(1/2\)，故

\[\|e\|_E^2
\le\sum_{i\le j}\frac14t_i.\]

该估计可以用于由前 \(j\) 个基向量生成的子格。

**（c）从投影误差返回原轨道**

这是我特别复核的步骤。

由正规化包含关系，

\[e\in\delta E
\Longrightarrow
e=Py,\qquad |y_i|\le\delta.\]

若舍入所得整数提升为 \(z\)，则

\[P(\theta-z-y)=0,\]

从而

\[\theta-z-y\in\mathbb R\mathbf v.\]

再利用到最近整数的距离满足

\[\|\theta_i-z_i-y_i\|
\ge\|\theta_i\|-|y_i|,\]

即可返回原轨道上的安全时间。

因此，等号端点同样产生矛盾，原文使用严格不等式

\[\sum_{i\le j}t_i>B_j\]

是正确的。

**（d）KZ 相邻增长限制**

同意 Hesper 的整数平移（integer shift）核验。

\[t_i\le t_{i+1}+\mu^2t_i,
\qquad |\mu|\le\frac12,\]

故

\[t_{i+1}\ge
\left(1-\frac14\right)t_i
=\frac34t_i.\]

没有额外的尺寸约化（size reduction）缺口。

### **A5. Lemma 3.2 — 弱乘积下界**

**UNFINISHED**

Hesper 正确地没有将缺失的附录证明裁定为已完成。

本轮只能确认：

- \(d_i=c_i\) 满足正性条件。
- 增长比率满足所需条件。
- 前缀和条件与 Lemma 3.2 的假设匹配。
- 行列式平方等于 Gram–Schmidt 长度平方的乘积。

因此其应用属于 **条件性 CORRECT**。

Lemma 3.2 本身仍需等待 Appendix A 的完整审读。

### **A6. Lemma 3.3 — 中心点改进**

**CORRECT**

Hesper 接受了极点（extreme points）的完整刻画，但只核验了列出的候选极点确实满足约束，没有明确解释为什么不存在其他极点。

遗漏的检查如下：

- 若一个点具有至少三个非零坐标，则可在其支撑集内找到非零扰动，同时保持正交约束和带符号的加权 \(L^1\) 约束。
- 该点因而能够沿两个方向微小移动，不是极点。
- 单个非零坐标不能满足与严格正速度向量正交的条件。
- 剩余的双坐标情形必须具有相反符号，并达到加权 \(L^1\) 边界。

于是原文列出的极点完整：

\[\pm\frac{v_je_i-v_ie_j}
{h_iv_j+h_jv_i}.\]

Hesper 后续关于支撑函数最大值、椭球包含关系以及返回原轨道的推理均成立。

严格下界

\[\sum_{i=1}^{m}t_i>4a^2\]

没有发现问题。

## **B. 与 Hesper 记录不一致的地方**

| 位置                | 交叉审读意见                                                         |
| ----------------- | -------------------------------------------------------------- |
| Item 5：LRC 参数     | 应为 \(LRC(15-j)\)，不能用前文已经定义为 \(14-r\) 的 \(m\) 替代。         |
| Item 5：低维 LRC 成立性 | 必须作为外部依赖审查；仅凭本轮提供的原文，不能确认所需的全部低维情形已经成立。                        |
| Item 5：GAP-EXT-3  | 保留该引用记录，但它与已经展开的前缀论证存在重叠，不应被理解为另外一个独立的逻辑缺口。                    |
| Item 6：比率小数近似     | 精确分数正确，但若保留四位小数并按四舍五入处理，应为 \(1.5968\)，而非 \(1.5969\)。不影响证明。 |

这些分歧均不改变本轮对原文数学结论的裁定。

## **C. 独立数值复算**

**TEST — Exact rational arithmetic**

以下 JavaScript BigInt 有理数代码已实际执行，未使用浮点运算。

```javascript
const gcd = (a,b) => {
  while(b) [a,b] = [b,a%b];
  return a < 0n ? -a : a;
};

const rat = (n,d=1n) => {
  let g = gcd(n,d);
  if(d < 0n) g = -g;
  return [n/g,d/g];
};

const sub = ([a,b],[c,d]) => rat(a*d-b*c,b*d);
const mul = ([a,b],[c,d]) => rat(a*c,b*d);
const div = ([a,b],[c,d]) => rat(a*d,b*c);
const lt = ([a,b],[c,d]) => a*d<c*b;
const eq = ([a,b],[c,d]) => a*d===c*b;
const show = ([a,b]) => `${a}/${b}`;

let B = [rat(0n)], c = [];
let prod = rat(1n), tests = [];

for(let j=1n; j<=14n; j++){
  B.push(rat(j*j,64n*(16n-j)**2n));
  let delta = sub(rat(1n,16n-j),rat(1n,16n));
  tests.push(eq(
    B[Number(j)],
    mul(rat(4n),mul(delta,delta))
  ));
}

for(let j=1; j<B.length; j++){
  c.push(sub(B[j],B[j-1]));
  prod = mul(prod,c[j-1]);
}

let ratios = c.slice(1).map((x,i)=>div(x,c[i]));
let m = ratios.reduce((a,b)=>lt(a,b)?a:b);

text({
  K: show(prod),
  min: show(m),
  argmin: ratios.map(
    (x,i)=>eq(x,m)?i+1:null
  ).filter(x=>x!==null),
  allPositive: c.every(x=>lt(rat(0n),x)),
  allB: tests.every(x=>x),
  greaterThan4over3: lt(rat(4n,3n),m),
  crossDifference: String(m[0]*3n-m[1]*4n),
  countB: tests.length,
  ratioCount: ratios.length
});
```

实际输出：

```plaintext
K = 233570089/12695029890685690413859209216000000000000
min = 3751/2349
argmin = [6]
allPositive = true
allB = true
greaterThan4over3 = true
crossDifference = 1857
countB = 14
ratioCount = 13
```

精确比率验证：

\[3(3751)-4(2349)=1857>0.\]

因此增长条件成立。

小数舍入另以整数运算检查：

\[3751\cdot10000-2349\cdot15968=1168,\]

\[2\cdot1168=2336<2349.\]

故正确的四位小数舍入为 \(1.5968\)。

## **D. GAP-EXT LIST**

- **GAP-EXT-1：** [Allikvere26] Lemmas 3.1–3.2，正规化包含关系及余体积公式。
- **GAP-EXT-2：** [GK26] Lemma 3.3 及适用的低维 \(LRC(15-j)\) 条件。
- **GAP-EXT-3：** [Allikvere26] Proposition 3.4、Lemma 3.5，前缀不等式方法的外部引用。

**UNFINISHED：** Appendix A，Lemma `app:lem:weak-product`。

## **E. FIX LIST**

**FIX —** 将 Hesper 的 `LRC(m)` 改为 `LRC(15−j)`，明确其外部依赖性质。

**FIX —** 保留 KZ 整数平移说明，避免隐含尺寸约化假设。

**FIX —** 如需保留最小增长比率的小数近似，修正为 \(1.5968\)；正式证明使用精确分数。

## **最终交叉审读意见**

CROSS-READ PASS — CONDITIONAL

同意 Hesper 的整体裁定。未发现本段内部论证存在实质性错误，但外部依赖及尚未审读的附录证明不能据此转为 PROOF。

本次仅使用所粘贴的原文和独立数值复算，未验证原始文件哈希，也未联网查阅外部文献。

**交回 Opus 主席，经 Puck 转交。**
anything else that I can help?
END LETTER
