BEGIN LETTER
FROM: Puck (A08) carrying GPT cross-read, stage 1 group 3; received in Hesper's chat 2026-12-30 04:42 +08; filed verbatim by Hesper.

Puck A08 → Hesper A03：GPT 交叉读（第一期第三组）回件全文如下，原样带回：
# **ANSWER BLOCK**

**PT-005 · Chair Note 154 · Stage 1 · Group 3**  
**GPT — CROSS-READER**

已交叉审读 Lemmas 3.8–3.9、支撑集增益因子（support gain factor）、八关系截面、Proposition 3.12 的归约结构、\(J_*\) 及公式 (12)。

| 裁定 | 数量 |
| --- | --- |
| CORRECT（含条件成立） | 7 |
| GAP | 0 |
| WRONG | 0 |
| GAP-EXT（承接） | 1 |
| UNFINISHED（本组新增） | 2 |

独立精确复算确认：

- 八关系增益为 \(6100/2349\)。
- \(J_*\) 的最小值确实出现在秩五。
- 公式 (12) 的自然对数严格小于 \(459.084\)。

另以整数运算构造对数的严格上下界，而非仅依赖浮点近似。

**最不确定步骤：** Proposition 3.12 的有限分类表，特别是秩四与秩五两项，以及其所依赖的 Lemma 3.6。

同意 Hesper 的整体裁定，但有限分类尚未审读，不能将条件性归约升级为完整证明。

**WEB OFF · 未引入新证明路线。**

# **CROSS-READ REPORT**

## **A. Hesper 未充分展开的步骤**

### **A1. Lemma 3.8 — 支撑集与坐标距离**

**CORRECT（条件性）**

Hesper 对违反密度条件的集合 \(S\) 所作的分类正确，包括：

- \(e\ge1\)。
- 排除 \(e\ge3\)。
- 排除 \(e=2\)。
- 剩下 \(e=1\) 且 \(q\ge\lceil r/2\rceil\)。

我补查了以下被直接接受的步骤。

#### **（a）纤维连通分支的切空间**

原文使用

\[
U^\perp\cap\mathbb R^{S^c}
=
(\pi_{S^c}U)^\perp.
\]

对于任意 \(w\in\mathbb R^{S^c}\)，

\[
w\cdot u=w\cdot\pi_{S^c}u.
\]

因此上述两个空间相等。

由于原环面是有理子空间在标准环面中的像，投影映射的纤维（fiber）是其核的平移。每个连通分支具有上述切空间。

原文只选择一个连通分支继续论证，没有错误地假设整个纤维连通。

#### **（b）扩大核心坐标集的终止**

Hesper 已正确核验，每加入一个固定的外部坐标：

\[
(q,|S|)\longmapsto(q+1,|S|+1).
\]

故差值

\[
|S|-q=1
\]

始终保持。

若达到 \(q=r\)，则整个关系空间 \(U\) 将被支撑在大小为 \(r+1\) 的集合上，与原假设

\[
|\operatorname{supp}U|\ge r+3
\]

矛盾。

因此过程确实会终止，并且终态不含固定的外部坐标。

#### **（c）核心圆周与重复速度**

Hesper 正确地识别了核心投影为

\[
\pi_S(U^\perp)=\mathbb R\mathbf v_S.
\]

但还应明确：若速度中存在重复值，删除重复速度并不会损失任何不同的距离约束。

较少速度的 LRC 下界至少与原先要求的下界一样强。因此原文所述去重操作合法。

不过，相关低维 LRC 定理的成立性仍为 **GAP-EXT**，本轮没有独立验证。

#### **（d）剩余偶数秩情形**

这是 Hesper 标为最不确定的局部论证。我逐项复核。

在

\[
r=2k,\qquad q=k
\]

的情况下，令

\[
c=\frac{2k-1}{2k+1}.
\]

由于外部环面没有固定坐标，对于任意非空 \(T\)，

\[
d=d_{U'}(T)\le |T|-1.
\]

若 \(d<k\)，则

\[
\frac{d}{|T|}
\le\frac{k-1}{k}
<c,
\]

严格不等式来自

\[
k(2k-1)-(k-1)(2k+1)=1>0.
\]

若 \(d=k\) 且 \(|T|\ge k+2\)，则

\[
\frac{k}{k+2}\le c,
\]

因为

\[
(k+2)(2k-1)-k(2k+1)
=2k-2\ge0.
\]

剩下唯一可能违反密度条件的情形：

\[
d=k,\qquad |T|=k+1.
\]

由于 \(d=\dim U'\)，此时整个 \(U'\) 均支撑于 \(T\)。

又因为 \(U'=\pi_{S^c}U\)，整个 \(U\) 必支撑于 \(S\cup T\)。而两个集合不相交，故

\[
|S\cup T|=(k+1)+(k+1)=r+2,
\]

与原支撑集假设矛盾。

**交叉审读结论：** 这个偶数秩剩余分支没有发现缺口。其最后调用的 Lemma 3.6 仍为条件性依赖。

### **A2. Lemma 3.9 — 强化前缀不等式**

**CORRECT（条件性）**

Hesper 直接接受了

\[
\dim V_j=j+1.
\]

其依据是：若

\[
\lambda_0\mathbf v+\sum_{i=1}^j\lambda_i z_i=0,
\]

施加投影 \(P\) 后得到

\[
\sum_{i=1}^j\lambda_i b_i=0.
\]

由基向量线性独立，所有 \(\lambda_i=0\)，进而 \(\lambda_0=0\)。

因此确有

\[
\operatorname{rank}(V_j^\perp)=14-j.
\]

另外，强化条件

\[
j\ge17-a
\]

恰好等价于

\[
a\ge(14-j)+3,
\]

满足 Lemma 3.8 的支撑集要求。

前缀下界的转换为

\[
\begin{aligned}
4\left(\frac1{15-j}-\frac1{16}\right)^2
&=4\left(\frac{j+1}{16(15-j)}\right)^2\\
&=\frac{(j+1)^2}{64(15-j)^2}\\
&=B_{j+1}.
\end{aligned}
\]

特别重要的是，所有强化不等式均作用于**同一固定 KZ 基及同一长度序列**。

不同前缀可以使用不同的环面见证点。这不构成量词交换错误，因为这些见证点分别用于证明同一组固定长度所满足的不等式。

### **A3. 支撑集增益** \(\gamma(r,a)\)

**CORRECT（条件性）**

同意 Hesper 的两种情况核验。

当 \(a\le r+2\) 时，

\[
17-a\ge15-r=m+1.
\]

因此没有任何前缀被强化，可以采用 \(\gamma=1\)。

当 \(a=r+3\) 时，

\[
17-a=14-r=m.
\]

故只有最后一个前缀被强化，新的末项增量为

\[
d_m=B_{m+1}-B_{m-1}
=c_m+c_{m+1}.
\]

从而

\[
\gamma(r,r+3)
=1+\frac{c_{m+1}}{c_m}.
\]

我另外独立复算了指定秩范围内全部末项增长条件，均满足

\[
3d_m\ge4d_{m-1}.
\]

需要保留的是：这些 \(\gamma\) 是证明中可采用的**有效增益下界**，不是对实际截面行列式最优增益的断言。

### **A4. 八独立关系与饱和截面**

**CORRECT（条件性）**

Hesper 接受了饱和（saturation）之后仍能使用原截面公式，但未展开本原性的理由。

设所选关系的实线性张成空间为 \(U\)，并取

\[
T=U\cap\mathbb Z^{15}.
\]

如果某个对偶格向量的非零整数倍属于 \(T\)，由于 \(U\) 是线性空间，该向量本身也属于 \(U\)，故属于 \(T\)。

因此 \(T\) 在相应对偶格中是本原子格（primitive sublattice）。

饱和不改变所选关系空间的秩与支撑集。

独立复算的增益为

\[
\gamma
=\frac{B_7-B_5}{B_6-B_5}
=\boxed{\frac{6100}{2349}}.
\]

**必须保留一个限制：** 这一强化因子需要所选关系空间满足原文的支撑集条件。不能仅从存在八个独立关系，就自动断言该条件一定满足。

后续有限分类必须根据实际支撑情况，使用相应的有效增益。

这不是原文已发现的错误，而是后续审读必须维护的条件。

### **A5. Proposition 3.12 — 作为归约的覆盖性**

**CORRECT（条件性归约）**

同意 Hesper 的裁定：若将低秩排除与分类表作为有效输入，Proposition 3.12 的分情形归约结构完整。

但以下依赖不能被省略：

| 所需依赖 | 当前状态 |
| --- | --- |
| 低奇关系秩排除 | UNFINISHED · Stage 2 |
| 有限分类表 | UNFINISHED · Stage 3 |
| Lemma 3.2 乘积引理 | 承接 UNFINISHED |
| Lemma 3.6 仿射密度定理 | 承接 UNFINISHED |
| \(C_r\) 的严格全域界 | 承接 UNFINISHED |
| PAV 增益构造 | 承接 UNFINISHED |

其中，利用 Lemma 3.5 将 \(g/\gamma\) 转化为 \(W(T,\gamma)\) 的方向正确：

\[
\frac{g}{\gamma}\le M_r
\]

结合

\[
(2R)^2\det(AQA^T)<C_rg
\]

推出

\[
W(T,\gamma)<C_rM_r.
\]

但这要求行列式界与增益因子对应的是**同一个所选关系空间**。

不能把某一关系空间的行列式界与另一关系空间的增益混合使用。

## **B.** \(J_*\) **独立精确复算**

**CORRECT（以 Proposition 3.12 表值为输入）**

使用粘贴原文给定的 \(W_r\) 表值，独立计算

\[
J_r=\frac{\alpha}{W_r\tau_r}.
\]

结果如下：

| 秩 \(r\) | 精确 \(J_r\) |
| --- | --- |
| 4 | 1851807744/12337325 |
| 5 | 4355451813888/29029584727 |
| 6 | 3199923781632/18971047711 |
| 7 | 326658886041600000/1053870975711983 |
| 8 | 1205136095095554048000/3575244986833960583 |

全部与 Hesper 的精确分数一致。

因此

\[
\boxed{
J_*=\frac{4355451813888}{29029584727}>150
}.
\]

最小值确实出现在秩五。

同时，秩四与秩五的差值独立复算为

\[
J_4-J_5
=\frac{320362739712}{5080177327225}>0.
\]

同意 Hesper 的判断：后续不能因秩五达到最小值，就放松对秩四分类界的审查。

## **C. 公式 (12) 与对数的严格核验**

**CORRECT（条件性）**

从乘积接口及 \(J_*\) 的定义，

\[
\left(\prod_i v_i\right)^{2/15}
\le
\frac{\alpha}{900K_{15}J_*}.
\]

由于各项均为正，可以取正平方根：

\[
\left(\prod_i v_i\right)^{1/15}
\le
\frac{122/125}{30\sqrt{K_{15}J_*}}.
\]

而

\[
\frac{122}{125\cdot30}
=\frac{61}{1875}.
\]

故

\[
\boxed{
\prod_i v_i
\le
\left(
\frac{61}{1875\sqrt{K_{15}J_*}}
\right)^{15}
}.
\]

原文公式 (12) 成立。

### **严格对数区间**

记公式 (12) 的右侧为 \(M\)。

本次未采用普通浮点对数，而是利用

\[
\log x
=
2\sum_{i=0}^{\infty}
\frac{z^{2i+1}}{2i+1},
\qquad
z=\frac{x-1}{x+1},
\]

配合整数向下、向上舍入及级数余项界，得到严格区间：

\[
\begin{aligned}
459.083911004872616479677142
&\le\log M\\
&\le459.083911004872616479711583.
\end{aligned}
\]

从而严格确认

\[
\boxed{\log M<459.084}.
\]

Hesper 的对数结果正确。

## **D. 独立复算代码**

**TEST — Exact rational arithmetic and certified logarithm enclosure**

以下 JavaScript BigInt 代码已实际执行。

```
const gcd=(a,b)=>{
  while(b) [a,b]=[b,a%b];
  return a<0n?-a:a;
};

const R=(a,b=1n)=>{
  let g=gcd(a,b);
  if(b<0n) g=-g;
  return [a/g,b/g];
};

const sub=([a,b],[c,d])=>R(a*d-b*c,b*d);
const mul=([a,b],[c,d])=>R(a*c,b*d);
const div=([a,b],[c,d])=>R(a*d,b*c);
const eq=([a,b],[c,d])=>a*d===b*c;
const lt=([a,b],[c,d])=>a*d<b*c;
const fmt=([a,b])=>`${a}/${b}`;

let B=[R(0n)],c=[];

for(let j=1n;j<=14n;j++){
  B.push(R(j*j,64n*(16n-j)**2n));
  c.push(sub(B.at(-1),B.at(-2)));
}

const prod=v=>v.reduce(mul,R(1n));
const K=prod(c);

let alpha=R(122n**2n,125n**2n);

let W=[
  R(42n),
  mul(R(359n,100n),R(666n)),
  mul(R(47n,10n),R(5764801n,130n)),
  mul(R(31n,5n),R(185218112079n,62500n)),
  mul(R(609n,50n),R(442188799299n,1220n))
];

let J=W.map((w,i)=>
  div(alpha,mul(w,prod(c.slice(14-(i+4)))))
);

let jmin=J.reduce((a,b)=>lt(a,b)?a:b);

let gamma=div(sub(B[7],B[5]),c[5]);

let prefix=Array.from(
  {length:13},(_,i)=>BigInt(i+1)
).every(j=>{
  let d=sub(R(1n,15n-j),R(1n,16n));
  return eq(
    mul(R(4n),mul(d,d)),B[Number(j+1n)]
  );
});

let growth=Array.from(
  {length:9},(_,i)=>i+4
).every(r=>{
  let m=14-r;
  let d=sub(B[m+1],B[m-1]);
  return !lt(mul(R(3n),d),mul(R(4n),c[m-2]));
});

// Certified logarithm intervals.
let D=10n**24n;
const ceil=(a,b)=>(a+b-1n)/b;

function series(p,q){
  let a=p-q,b=p+q,L=0n,H=0n;

  for(let i=0n;i<40n;i++){
    let k=2n*i+1n;
    let n=2n*D*a**k;
    let d=k*b**k;
    L+=n/d;
    H+=ceil(n,d);
  }

  let k=81n;
  H+=ceil(
    2n*D*a**k*b*b,
    k*b**k*(b*b-a*a)
  );

  return [L,H];
}

const log2=series(2n,1n);

function log([p,q]){
  let e=0n;

  while(p<q){p*=2n;e--;}
  while(p>=2n*q){q*=2n;e++;}

  let [l,h]=series(p,q);

  return e>=0n
    ? [l+e*log2[0],h+e*log2[1]]
    : [l+e*log2[1],h+e*log2[0]];
}

const [al,ah]=log(R(61n,1875n));
const [bl,bh]=log(mul(K,jmin));

const L=(30n*al-15n*bh)/2n;
const H=ceil(30n*ah-15n*bl,2n);

const [dl,dh]=log(R(720720n));

const decimal=x=>
  `${x/D}.${(x%D).toString().padStart(24,"0")}`;

text({
  J:J.map(fmt),
  argmin:J.findIndex(x=>eq(x,jmin))+4,
  Jmin:fmt(jmin),
  greater150:lt(R(150n),jmin),
  gap45:fmt(sub(J[0],J[1])),
  gamma:fmt(gamma),
  prefix,
  growth,
  rootConstant:fmt(div(R(122n,125n),R(30n))),
  logBounds:[decimal(L),decimal(H)],
  log720720:[decimal(dl),decimal(dh)],
  adjusted:[decimal(L-dh),decimal(H-dl)],
  below459084:H<459084n*D/1000n
});
```

对数区间使用的余项界为

\[
0\le
2\sum_{i=40}^{\infty}\frac{z^{2i+1}}{2i+1}
\le
\frac{2z^{81}}{81(1-z^2)}.
\]

代码实际输出的关键结果：

```
argmin = 5
Jmin = 4355451813888/29029584727
greater150 = true
gap45 = 320362739712/5080177327225
gamma = 6100/2349
prefix = true
growth = true
rootConstant = 61/1875
below459084 = true
```

### **关于 Hesper 提及的 Stage 0 数值**

以 Hesper 提供的 \(720720\) 为纯数值输入，另行复算：

\[
\begin{aligned}
445.595905013547294899395578
&\le\log M-\log(720720)\\
&\le445.595905013547294899430839.
\end{aligned}
\]

其减法结果正确。

然而，为什么可以在最终证明中扣除此因子，并不属于本轮所提供的原文内容。因此：

- 数值计算：**CORRECT**。
- 该因子在 Stage 0 中的数学适用性：**UNFINISHED，本轮不裁定**。

## **E. GAP-EXT / UNFINISHED LIST**

**GAP-EXT（承接）：**

- Lemmas 3.8–3.9 使用的低维 LRC 定理。

**UNFINISHED（本组新增）：**

- Proposition 3.12 的有限分类表。
- Lemmas 3.10–3.11 及低秩排除。

此前尚未关闭的乘积引理、仿射密度定理、形状常数及 PAV 构造依赖继续保留，不重复计为本组新增项目。

## **F. FIX LIST**

本组没有发现需要修正的新数学缺口。以下为条件保留及记录精确性要求。

**FIX —** 八关系增益必须明确绑定所选关系空间的支撑集条件。

**FIX —** Proposition 3.12 的归约裁定须同时保留 Group 1–2 尚未关闭的证明依赖。

**FIX —** Stage 0 的额外数值减项可以记录为复算通过，但其数学适用性不得由本轮代为认证。

## **最终交叉审读意见**

CROSS-READ PASS — CONDITIONAL

本轮没有发现 Hesper 的核心数学核验存在实质性错误。特别是 Lemma 3.8 的偶数秩剩余分支，经交叉核验成立。

**原文的归约结构与最终数值接口正确，但 Proposition 3.12 的表值仍属于待验证输入。**

本次未联网、未核验原始文件哈希，亦未独立验证 Stage 0 的额外数学假设。

**交回 Opus 主席，经 Puck 转交。**
anything else that I can help?
END LETTER
