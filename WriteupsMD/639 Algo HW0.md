**Problem 1**

1. Options one and two use $min(n,m)$ and thus do not properly multiply out the matrix with the vector. It is not correct to cut off operations partway through the operation. Options two and four have swapped indices and do not carry out proper multiplication. In addition the dimensions do not match. Only option 3 properly sums matrix vector dot products to compute $x^\top Ay$.

2. Let $x\in \mathbb{R}$ and define $f(x)=x^2-4x-11$.

a. Want to find min$_{x\in\mathbb{R}}f(x)$. This is the minimum of the parabola. Solving for the minimum using the first derivative: $f'(x)=2x-4$ and taking $f'(x)=0$ yields $x=2$. $f(2)=4-8-11=-15$. Thus min$_{x\in\mathbb{R}}f(x)=-15$.

b. Want to find min$_{x\in\mathbf{[0,1]}}f(x)$. From the first derivative we know the function is decreasing over $[0,1]$. Thus the minimum is at 1. $f(1)=-14$. Thus min$_{x\in\mathbf{[0,1]}}f(x)=-14$

3. Consider the joint probability table where both $A$ and $B$ are binary random variables

a. $P(A=0|B=1)=\frac{0.1}{0.1+0.4}=0.2$

b. $P(A=1 \text{ or } B=1)=1-P(A=0 \text{ and } B=0)=1-0.3=0.7$

4. State if the following sentences on probability are True of False.

a. For any events $A,B$ we have $P(A\cup B)=P(A)+P(B)-P(A\cap B)$. **True**.

b. For any events $A,B$ we have $P(A\cap B)=P(A|B)P(B)$. **True**.

c. For any events $A,B$ we have $P(A|B)P(A)=P(B|A)P(B)$. **False**.

d. If $A$ and $B$ are independent events then $A^c$ and $B^c$ are independent. **True**.

5. Let $\mathcal{X}$, $\mathcal{Y}$ be sets and $f:\mathcal{X}\times\mathcal{Y}\rightarrow \mathbb{R},g:\mathcal{X}\rightarrow\mathbb{R},h:\mathcal{Y}\rightarrow\mathbb{R}$ be real-valued functions.

a. Find the negation of $(\forall x\in\mathcal{X}(\exists y\in\mathcal{Y}(f(x,y)>0)))$.

$\neg(\forall x\in\mathcal{X}(\exists y\in\mathcal{Y}(f(x,y)>0)))$.

$(\exists x\in\mathcal{X}\neg(\exists y\in\mathcal{Y}(f(x,y)>0)))$.

$(\exists x\in\mathcal{X}(\forall y\in\mathcal{Y}\neg(f(x,y)>0)))$.

$(\exists x\in\mathcal{X}(\forall y\in\mathcal{Y}(f(x,y)\leq0)))$.

b. Find the contrapositive of: If there exists $x\in\mathcal{X}$, such that $g(x)>0$, then for all $y\in\mathcal{Y}$ we have $h(y)>0$.

If there exists $y\in\mathcal{Y}$ such that $h(y)\leq 0$, then for all $x\in\mathcal{X},g(x)\leq 0$.

c. Find the converse of: If there exists $x\in\mathcal{X}$, such that $g(x)>0$, then there exists $y\in\mathcal{Y}$ such that $h(y)>0$.

If there exists $y\in\mathcal{Y}$ such that $h(y)>0$ then there exists $x\in\mathcal{X}$, such that $g(x)>0$.

6. Let $A\in\mathbb{R}^{n\times m}$ be a matrix. Prove that $\max\limits_{i}\min\limits_{j} A_{i,j}\leq \min\limits_{j}\max\limits_{i} A_{i,j}$.

Intuitively maximizing and then minimizing is better than minimizing and then maximizing.

7. Let $G=(V,E)$ be a finite directed graph in which every vertex has exactly one outgoing edge. Show that $G$ contains at least one directed cycle.

Consider an arbitrary graph of this sort. Choose a starting vertex in any way and consider walking the graph by repeatedly walking from the current vertex along its edge to the next vertex. One of two cases are possible when entering a vertex: 1. the vertex is already seen. In this case there is cycle along which we walked. 2. the vertex is not already seen. In a graph without a cycle the second case must repeat every time we walk along an edge. Therefore after n steps n new vertices must be encountered. This is a finite graph so there is some integer k number of vertices in the graph. After k-1 steps either k vertices or at least one cycle will have been encountered. And on the k-th step if no cycles have been encountered so far the next vertex must be a repeat vertex, forming a cycle.

8. Let $G=(V_1\cup V_2, E)$ be a finite (undirected) bipartite graph. A *matching* is a set of edges $M\subseteq E$ such that no two edges in $M$ share a common endpoint.

a. Prove that if $M$ is a matching, then $|M|\leq\min\{ |V_1|,|V_2|\}$

**Assume for contradiction** $|M|>\min\{ |V_1|,|V_2|\}$. Without loss of generality assume $|V_1|<|V_2|$. These assumptions imply the number of edges in the matching is greater than the number of vertices in $V_1$. Because this is a bipartite matching we know each edge in the matching has exactly one endpoint in $V_1$. Therefore we know the number of matching endpoints in $V_1$ is greater than the number of vertices in $V_1$. Therefore some edges in the matching must share an endpoint in $V_1$. However this is a contradiction with the specification. Therefore the original statement is not false. That is, $|M|\leq\min\{ |V_1|,|V_2|\}$.

b. A matching $M$ is called *maximal* if no edge can be added to $M$ without violating the matching property, and *maximum* if it has the largest possible cardinality among all matchings. Give an example of a bipartite graph and a matching that is maximal but not maximum.

$V_1=\{v_1,v_2\},V_2=\{v_3,v_4\},E=\{(v_1,v_3),(v_1,v_4),(v_2,v_4)\},G=(V_1\cup V_2,E),M=\{(v_1,v_4)\}.$

c. Suppose every vertex in $V_1$ has degree at least 1. Does this guarantee the existence of a matching that covers all vertices in $V_1$? Either prove the statement or give a counterexample.

$V_1=\{v_1,v_2\},V_2=\{v_3\},E=\{(v_1,v_3),(v_2,v_3)\},G=(V_1\cup V_2,E).$

**Problem 2**

1. Suppose Bob is using $x_B$ resources. How many resources should Alice use to maximize her utility?

We wish to compute the maximum $u_A$ for any $x_B$. We are maximizing $x_A(100-x_A-x_B)$, which expands to $-x_A^2-x_Ax_B+100x_A$. The partial derivative with respect to $x_A$ is $-2x_A-x_B+100$. Therefore $u_X$ increases as $x_A$ increases up until $2x_A+x_B\geq 100$. The optimal value for $x_A$ is $(100-x_B)/2$.

2. 

a. $u_A(25,25)=25(100-25-25)=2*25^2=1250$. $u_B(25,25)=25(100-25-25)=2*25^2=1250$

b. If $x_B=25$ then $x_A=(100-25)/2=37.5$ maximizes $u_A(x_A,x_B)$. Alice should increase the amount of CPUs she uses to 37.5.

3. 

a. $u_A(100/3,100/3)=100/3(100-100/3-100/3)=100/3*100/3=10,000/9$. $u_B(100/3,100/3)=100/3(100-100/3-100/3)=100/3*100/3=10,000/9$

b. Assuming $x_B=100/3$ the maximum $u_A$ occurs when $x_A=(100-100/3)/2=100/3$. Symmetric calculation shows when $x_A=100/3$ the maximum $u_B$ occurs when $x_B=100/3$.

4. This is a tragedy of the commons because both people are individually incentived to spend a communal resource, but the overall effect is that the community is worse off if everyone acts fully in their best interest. If both people were able to come together and agree to use 100/3 of the CPU's and leave 100/3 unused, they would both have 10,000/9 utility. Between the two of them 2222.22 utility would be had. However, if they start out with 25 CPU's each then each individual is personally incentivized to get more CPU's. Say person A follows their interests they take 37.5 CPUs. And person B responds by taking the individually optimal action of getting 31.25 CPU's. Now the total utility both people are extracting is worse than if they had communally used less CPU's. $u_a=37.5(100-37.5-31.25)=1171.875$ and $u_b=31.25(100-37.5-31.25)=976.5625$. And the sum $u_a+u_b=2148.4375$, which is lower than the 2222.2 utility possible with collaboration.

**Problem 3**

1. We wish to maximize $u_A(x_A)+u_B(x_B)=\sqrt{x_A}+\sqrt{x_B}$. Additionally we have and $x_A+x_B=100$. First note that $x_B=100-x_A$. So we can maximize $\sqrt{x_A}+\sqrt{100-x_A}$. We take the first derivative: $0.5/\sqrt{x_A}-0.5/\sqrt{100-x_A}$. And setting to zero and solving for $x_A$ we find the only critical point is $x_A=50$. Thus the maximum occurs at 50 or a domain endpoint, 0 or 100. Plugging in we find the maximum is at $x_A=50$, and $u_A(x_A)+u_B(x_B)=\sqrt{50}+\sqrt{50}=14.142$. This solution violates the individual rationality requirement because $x_A$ gets 7.0710678 utility which is less than they would without taking any deals and just buying 64 CPU's for themselves, resulting in 8 utility.

2. Because the square root function rewards less utility the more CPUs one already has, to maximize utility the next CPU should be given to the person who currently has less CPUs. This means that to maximize utility subject to the new constraints $x_B$ will get all additional CPUs. $x_A=64$ and $x_B=36$.

3. This allocation strategy simplifies to $u_A(x_A)-u_B(x_B)=4$, and $x_A+x_B=100$. Similar to the substitution strategy in part 1, we can solve $\sqrt{x_A}-\sqrt{100-x_A}=4$. By algebra we find $x_A=77.13,x_B=22.87$.

4. We want to find $x_A$ to maximize $\log(u_A(x_A)-u_A(64))+\log(u_B(x_B)-u_B(16))$ where $x_A+x_B=100$. We simplify:

$$
\begin{aligned}
    &\operatorname*{argmax}\log(u_A(x_A)-u_A(64))+\log(u_B(x_B)-u_B(16)) \\
    =&\operatorname*{argmax}\log(u_A(x_A)-8)+\log(u_B(x_B)-4) \\
    =&\operatorname*{argmax}\log(\sqrt{x_A}-8)+\log(\sqrt{100-x_A}-4) \\
    =&\operatorname*{argmax}\log((\sqrt{x_A}-8)(\sqrt{100-x_A}-4)) \\
    =&\operatorname*{argmax}(\sqrt{x_A}-8)(\sqrt{100-x_A}-4) \\
    =&\operatorname*{argmax}(\sqrt{x_A}\sqrt{100-x_A}-4\sqrt{x_A}-8\sqrt{100-x_A}+32) \\
    =&\operatorname*{argmax}(\sqrt{x_A}\sqrt{100-x_A}-4\sqrt{x_A}-8\sqrt{100-x_A}) \\
    &\text{Let } a=\sqrt{x_A},b=\sqrt{100-x_A}\text{ Implying } a^2+b^2=100 \\
    =&\operatorname*{argmax}(ab-4a-8b)
\end{aligned}
$$

Let us maximize $ab-4a-8b+$ subject to $a^2+b^2=100$ using a Lagrangian.

$\mathcal{L}=ab-4a-8b+\lambda(100-a^2-b^2)$

Taking partial derivatives we get the system:

$0=b-4-2\lambda a$,  $0=a-8-2\lambda b$,  $0=100-a^2-b^2$

Using the first two equations: $2\lambda=\frac{b-4}{a}$ and $2\lambda=\frac{a-8}{b}$

So $\frac{b-4}{a}=\frac{a-8}{b}$. Simplifying gives $b^2-4b=a^2-8a$.

Using $b^2=100-a^2$ gives $100-a^2-4b=a^2-8a$, and further $b=-0.5a^2+2a+25$.

Substituting into $a^2+b^2=100$, we have: $a^2+(-0.5a^2+2a+25)^2=100$.

Algebra results in a quintic: $0=a^4-8a^3-80a^2+400a+2100$.

The solutions are: $a=9.68,a=8.62$. By second derivative we accept $a=8.62$.

Substituting back to $x_A$ we have $x_A=74.3$. And $x_B=25.7$.