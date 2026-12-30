# Construction notes

[Matrix files and verification](README.md) · [References](#references)

Each text file contains one complete matrix, with digit $k$ denoting $i^k$. These notes explain how to inspect the matrices without repeating the searches. The references credit methods and search ideas. Zaitsev’s catalogue lists all 18 orders as unresolved on 26 December 2026. This comparison leaves historical priority open.

Write $C_d$ for the additive cyclic group of order $d$. A border of width $b$ adds $b$ rows and $b$ columns. The border comes last except at orders 446, 826 and 974, where it comes first.

## A common construction for 13 orders

The following formula covers all the orders in this collection except 446, 478, 826, 886 and 974. It extends the array in [Szöllősi’s Theorem 4](https://arxiv.org/abs/2603.09572), itself a modification of a construction of Kharaghani and Seberry. Szöllősi uses four circulant matrices with the first two symmetric. Here the two pairs of functions can have different reflection symmetries.

Kishan Kumar’s [notes on abelian groups and searches](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/README.md) describe how to find sign sequences by matching autocorrelations. His [bordered](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/BORDERED.md) and [character-bordered](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/TBORDERED.md) arrays give the background for the small borders below. The latter construction uses characters of a quotient group to prescribe which inner products the border must cancel.

Take four functions $a,b,c,d$ from a finite abelian group $G$ to $\lbrace 1,-1\rbrace$. Choose an automorphism $\alpha$ with $\alpha^2=1$ and set $\beta(x)=-\alpha(x)$. The first two functions are invariant under $\alpha$ and the last two under $\beta$. For these 13 orders, $\alpha$ fixes every coordinate that its description leaves unmentioned. The rule $\beta=-\alpha$ applies to the whole group.

Let $A_{x,y}=a(y-x)$ and define $B,C,D$ likewise. Write $MP_\gamma$ for the matrix whose column $y$ is column $\gamma(y)$ of $M$. With $t=(1+i)/2$, the core is

$$
\begin{gathered}
X=tA+\overline{t}BP_\beta,\qquad
Y=tC+\overline{t}DP_\alpha,\\
K=\begin{pmatrix}X&Y\\Y^{\ast}&-X^{\ast}\end{pmatrix}.
\end{gathered}
$$

The difference matrices commute. Conjugating by $P_\beta$ transposes $A,B$ and fixes $C,D$, while $P_\alpha$ does the reverse. This gives $XY=YX$ and cancels the mixed terms in the diagonal blocks of $KK^{\ast}$. Each diagonal block is $(AA^T+BB^T+CC^T+DD^T)/2$. Thus the search can work with the sum of four periodic autocorrelations

$$
R(s)=\sum_{j=1}^4\sum_{x\in G} f_j(x)f_j(x+s),\qquad (f_1,f_2,f_3,f_4)=(a,b,c,d).
$$

If $R(s)=0$ at every nonzero shift, the core already has orthogonal rows. For a border placed last, write $H=\left(\begin{smallmatrix}K&L\\ T&Z\end{smallmatrix}\right)$, where $K$ has order $m$ and $Z$ has order $b$. For $n=m+b$ the three conditions for $HH^{\ast}=nI_n$ are

$$
KK^{\ast}+LL^{\ast}=nI_m,\qquad KT^{\ast}+LZ^{\ast}=0,\qquad TT^{\ast}+ZZ^{\ast}=nI_b.
$$

The first equation shows what the border columns must cancel. The second checks that the new rows are orthogonal to the extended core rows. The third checks the new rows against one another.

**Recovering the four functions for these 13 orders.** Take the first $2|G|$ entries of the first row and split them into equal halves $X_0,Y_0$. Index each half in the stated coordinate order, starting at zero with the last coordinate varying fastest. For $u(z)=\operatorname{Re}z+\operatorname{Im}z$ and $v(z)=\operatorname{Re}z-\operatorname{Im}z$, the inverse formulas are

$$
\begin{aligned}
a(y)&=u(X_0(y)), & b(y)&=v(X_0(\beta(y))),\\
c(y)&=u(Y_0(y)), & d(y)&=v(Y_0(\alpha(y))).
\end{aligned}
$$

These functions reconstruct the entire core. The remaining rows and columns can be read directly from the file. For orders 718 and 838 the recovered functions are already in the order and sign convention of the common formula.

## Individual orders

### Order 446

Four sign sequences on $C_{222}$ have combined autocorrelation $-4$ at every nonzero shift. The first two change sign under $j\mapsto111-j$. Put $X=tA+\bar t B$ and define

$$
Y_{x,y}=t c(y-x)+\bar t d(x+y),\qquad
V_{x,y}=t c(y-x)-\bar t d(x+y+111).
$$

The core is $\left(\begin{smallmatrix}X&Y\\ V^{\ast}&-X^{\ast}\end{smallmatrix}\right)$. The sign change and half-period shift occur **before** taking the adjoint. Two leading rows and columns complete the matrix.

The search used the half-sums and half-differences of the two parity layers. This is [Miyamoto’s decomposition](https://doi.org/10.1016/0097-3165(91)90008-5) as described in [Claude, §4.3](https://hexagonmath.org/pdf/2611.00637v1). The four sequences came from a separate search with the shifted reflection above.

### Order 478

Each half of the core is indexed by $C_2^3\times C_{29}$. In the upper-right block, one term uses the sum of the two indices modulo 29 and flips the last bit of their binary difference. More precisely, for $e=(0,0,1,0)$ the blocks are

$$
X=-tA+\bar t B,\qquad Y_{x,y}=i\big(t c(y-x)+\bar t d(x+y+e)\big).
$$

The lower blocks are $Y^{\ast}$ and $-X^{\ast}$. Repeating each row of two $16\times14$ phase tables 29 times gives $L$ and $-T^{\ast}$. The corner is $Z=-TK^{\ast}L/464$.

Kumar’s [construction for order 1910](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/README.md), linked there to entry 3820, motivated the group and order-seven symmetry used in the search. His auxiliary matrix of order 478 is a **conference matrix** with zero diagonal. The four sign sequences and compatible border for the full $BH(478,4)$ here were computed separately.

### Order 506

On $C_3^2\times C_2^2\times C_7$, $\alpha$ negates the last coordinate. The function sums are $(0,0,0,2)$ and $R(s)=-4$ for every nonzero shift. Two border columns, constant on each half, cancel the resulting inner products.

### Order 574

On $C_7\times C_{41}$, $\alpha$ negates the first coordinate. The four functions have sums $(9,9,19,25)$ and $R$ vanishes at all 286 nonzero shifts.

### Order 598

On $C_{13}\times C_{23}$, $\alpha$ negates the first coordinate. The sums are $(11,11,15,27)$ and $R$ vanishes at all 298 nonzero shifts.

### Order 606

On $C_3\times C_{101}$, $\alpha$ negates the first coordinate. The sums are $(7,21,19,19)$ and $R$ vanishes at all 302 nonzero shifts.

### Order 622

On $C_2^2\times C_{11}\times C_7$, $\alpha$ negates the coordinate modulo 11. The two binary coordinates select one of four rows in each half of the six-column border $L$. In each of $L$ and $-T^{\ast}$, eight distinct rows occur 77 times apiece.

### Order 658

On $C_2^2\times C_3^2\times C_3^2$, $\alpha$ sends the binary pair $(r,s)$ to $(r,r+s)$ and negates the first ternary pair. The first ternary pair and the choice of half select one of 18 rows of the ten-column border. Each row occurs 36 times.

### Order 682

On $C_{11}\times C_{31}$, $\alpha$ negates the first coordinate. The sums are $(-9,-29,1,21)$ and $R$ vanishes at all 340 nonzero shifts.

### Order 694

On $C_3\times C_2\times C_3\times C_{19}$, $\alpha$ negates both ternary coordinates. The corner has diagonal $i$ and first row and column otherwise equal to 1. For the other nine indices, two distinct cells of a three-by-three grid give $+1$ if they share a row or column and $-1$ otherwise.

The search adapted the method of lifting through two quotients used for real order 1388 in [Claude, §§4.4 and 5.7](https://hexagonmath.org/pdf/2611.00637v1). Summing over the last coordinate gives a projection onto 18 points. Summing over the first gives a projection onto 114 points. A direct quaternary search produced the four sign functions.

### Order 718

On $C_2\times C_4^2\times C_{11}$, $\alpha$ negates both coordinates modulo 4. The binary coordinate and the two parities give eight classes of 44 points each. Two tables of size $16\times14$ specify $L$ and $-T^{\ast}$, with one row per class in each half. The corner is $Z=-TK^{\ast}L/704$.

If $a_0,b_0,c_0,d_0$ denote the four sign functions found in the search and $\tau$ exchanges the two binary layers, the common formula uses $(a_0\circ\tau,-b_0\circ\tau,c_0,-d_0\circ\tau)$. The reconstruction matches all $718^2$ entries of the [matrix file](0002-0998/BH718.txt).

### Order 826

This construction adapts the real translation method of [Burdette and Nicoară, §5, Theorem 5.1](https://arxiv.org/abs/2612.25699). A block built from the quadratic character over $\mathbb F_{409}$ uses the translation $x\mapsto x+102$ on $C_{204}$ to pair indices. For the second block, apply a signed row permutation to the Paley conference matrix of order 104 over $\mathbb F_{103}$. Take its Kronecker product with the order-two Hadamard matrix and delete the first four rows and columns. The remaining zero blocks align with the pairs.

Two complex matrices $A,B$ of order 408 give the core $\left(\begin{smallmatrix}A+B&A-B\\ A-B&A+B\end{smallmatrix}\right)$. Ten leading rows and columns complete the array, which is then divided by $1+i$.

### Order 838

On $C_2\times C_4^2\times C_{13}$, write $x=(e,r,s,z)$. The map $\alpha$ sends the middle pair to $(-r+2s,2r+s)$ modulo 4. Put $h(x)=(e,-s,r-s,3z)$. The sign functions $a_0,b_0$ are constant on orbits of $\langle h,\beta\rangle$, and $c_0,d_0$ on orbits of $\langle h,\alpha\rangle$. They require $72+72+88+88=320$ orbit signs in total.

The common formula uses $(d_0,-c_0,-a_0,-b_0)$. The three patterns $(-1)^r$, $(-1)^s$ and $(-1)^{r+s}$ supply the six border columns by pairing signed copies across the two halves. The reconstruction matches all $838^2$ entries of the [matrix file](0002-0998/BH838.txt).

### Order 886

On $C_2\times C_3\times C_{73}$, reversing the last coordinate exchanges the two binary layers of the last two sign functions. Let $P$ reverse the last coordinate, $Q$ reverse the middle coordinate and $S$ switch the binary layer. These permutations act on columns. The upper blocks are $X=tA+\bar t BP$ and $Y=tC+\bar t DQ$. The lower blocks are $Y^{\ast}$ and $-(tA+\bar t BSP)^{\ast}$. Two $12\times10$ tables, each with rows repeated 73 times, give $L$ and $-T^{\ast}$. The corner has order 10.

### Order 958

On $C_2^2\times C_7\times C_{17}$, $\alpha$ negates the coordinate modulo 7. The relation $b(x,y,z)=a(x,y,4z)$ couples the first two functions, where $x$ denotes the binary pair. Across the 952 core rows, each of the six border columns is constant on groups of 119 consecutive rows.

The group and multiplier choices drew on the real order-1916 construction in [Claude, §5.5 and Table A2](https://hexagonmath.org/pdf/2611.00637v1). The search used the two reflections from the order-622 approach and the six-row borders at orders 214 and 358 as models. The procedure used to find compatible border tables at order 358, based on [Kumar’s character-bordered array](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/TBORDERED.md), gives the two tables for this core.

### Order 974

Use $C_2\times\mathbb F_{243}$ with the field written additively. A multiplicative subgroup of order 11 partitions the nonzero field elements into 22 orbits. The first two functions change sign under $(e,x)\mapsto(1-e,-x)$. The combined autocorrelation is $-4$ away from zero. The block formulas at [order 446](#order-446) apply with the shift by 111 replaced by addition of $(1,0)$ in this group. Two leading rows and columns complete the matrix.

### Order 982

On $C_2\times C_5\times\mathbb F_7^2$, $\alpha$ negates the coordinate modulo 5. In each plane take the eight lines through the origin, omitting the origin itself. The last two functions are constant on every such line. Each of the first two is constant on most lines and uses a signed quadratic character of the nonzero scalar on each exceptional line. The function sums are $(2,0,0,0)$.

### Order 986

On $C_{17}\times C_{29}$, $\alpha$ negates the first coordinate. All four functions are invariant under multiplication by 16 on the second coordinate. Matching pairs of autocorrelation vectors gives $R(s)=0$ at all 492 nonzero shifts.

## References

- Vlad Zaitsev, [*Quaternary Hadamard matrices*](https://www.cs.uleth.ca/~zaitsevv/quaternary.html). The 26 December 2026 list identifies the 18 orders used here.
- H. Kharaghani and J. Seberry, [*The excess of complex Hadamard matrices*](https://doi.org/10.1007/BF01195326), Graphs and Combinatorics **9** (1993), 47–56, Lemma 3.
- Ferenc Szöllősi, [*A complex Hadamard matrix of order 94*](https://arxiv.org/abs/2603.09572), Theorem 4.
- Kishan Kumar, [*Hadamard*](https://github.com/vatskishan03/Hadamard). See the [quaternary constructions](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/README.md), [bordered array](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/BORDERED.md), [character-bordered array](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/TBORDERED.md), [search notes](https://github.com/vatskishan03/Hadamard/blob/main/search/NOTES.md) and [certificate for 1910](https://github.com/vatskishan03/Hadamard/blob/main/complex-hadamard/C1910.json).
- Masahiko Miyamoto, [*A construction of Hadamard matrices*](https://doi.org/10.1016/0097-3165(91)90008-5), Journal of Combinatorial Theory, Series A **57** (1991), 86–108, §4.
- Claude, [*Hadamard matrices of orders 668, 716, 892, 1132, 1244, 1388, 1436, 1676, 1772, 1916, 1948 and 1964*](https://hexagonmath.org/pdf/2611.00637v1), Hexagon 2611.00637v1 (2026), §§4.3–4.4, 5.5, 5.7 and Table A2.
- Tibor Burdette and Remus Nicoară, [*A three-entry approach to real Hadamard matrices*](https://arxiv.org/abs/2612.25699), §5, Theorem 5.1.
- R. E. A. C. Paley, [*On orthogonal matrices*](https://doi.org/10.1002/sapm1933121311), Journal of Mathematics and Physics **12** (1933), 311–320.
