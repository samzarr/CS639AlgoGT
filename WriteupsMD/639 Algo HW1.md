
## Problem 4.1

We wish to show $\psi$ is a potential function for this game where $\psi(a)=\sum\limits_{k=1}^K\sum\limits_{l=1}^{N_k(a)}\frac{v_k}{l}$
$\psi$ is a potential function if $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i}), \ \forall a_i,a_i'\in \mathcal{A}_i$ and $\forall a_{-i}\in\mathcal{A}_{-i}$. Consider player i switches from city $a_i$ to city $a_i'$. Assuming all other players don't change their city, we have $u_i(a_i,a_{-1})-u_i(a_i',a_{-i})=\frac{v_{a_i}}{N_{a_i}(a,a_{-i})}-\frac{v_{a_i'}}{N_{a'_i}(a',a_{-i})}$. Now consider $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})$. For all cities that aren't $a_i$ or $a_i'$ the value extracted from the city will remain the same. So 
$$
\begin{align*}
    \psi(a_i,a_{-i})-\psi(a_i',a_{-i}) \\
    =\sum\limits_{k=1}^K\sum\limits_{l=1}^{N_k(a,a_{-i})}\frac{v_k}{l}-\sum\limits_{k=1}^K\sum\limits_{l=1}^{N_k(a',a_{-i})}\frac{v_k}{l} \\
    =\sum\limits_{k=1}^K(\sum\limits_{l=1}^{N_k(a,a_{-i})}\frac{v_k}{l}-\sum\limits_{l=1}^{N_k(a',a_{-i})}\frac{v_k}{l})
\end{align*}
$$
And since $a_i$ gained a team and a' lost a team, we know $$N_{a_i}(a_i,a_{-i})-1=N_{a_i}(a_i',a_{-i})$$ and
$$N_{a_i}(a_i,a_{-i})+1=N_{a_i}(a_i',a_{-i})$$
Thus the summation is equal to $$(\sum\limits_{l=1}^{N_{a_{i}}(a,a_{-i})}0+\frac{v_{a_i}}{N_{a_i}(a,a_{-i})})+(\sum\limits_{l=1}^{N_{a_{i}}(a',a_{-i})}0-\frac{v_{a_i}}{N_{a_i}(a,a_{-i})})$$
And this exactly matches what we know to be $u_i(a_i,a_{-1})-u_i(a_i',a_{-i})$. Thus we have shown that $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i}), \ \forall a_i,a_i'\in \mathcal{A}_i$ so $\psi$ is a valid potential function for this game.

**4.2**
If $J(a)\neq J^{\text{OPT}}$ then $V(J^{\text{OPT}})\geq V(J(a))$. In addition $n\geq m$ as no more than $n$ cities can be chosen by $n$ teams. $u_i(a_i,a_{-i})=\frac{v_{a_i}}{N_{a_i}(a)}$ .

Wlog consider the perspective of some team $i$. Let $J_F$ be the as yet unused cities in $J^{OPT}$. So $J_F=J^{OPT} \text{ \\ } J(a)$. We know $|J_F|\geq n-m>0$ and we define $J_F'\subseteq J_{F}|$ to be the $n-m$ most valuable cities in $J_F$. 

We can see that $V(J_F')=V(J^{OPT}\cap J(a))\geq V(J^{OPT})-V(J(a))$.
Now consider that our arbitrary team $i$ is deciding which city $j\in J_F'$ to choose. Since $a$ is a NE there can be no choice that gives $i$ more utility than $a_i$. That is, $u_i(a_i,a_{-i})\geq u_i(j,a_{-i}) \ \forall j\in J_{F}'$.
We can sum both sides of the equality for all $j$, which gives us the new inequality
$\sum\limits_{j\in J_F'}u_i(a_i,a_{-i})\geq \sum\limits_{j\in J_F'}u_i(j,a_{-i})$. And the RHS=$V(J_{F}')$ by $u_i(j,a_{-i})=v_j/1$ and the fact that $N_j(j,a_{-i})=1$.
Using this and equivalences we found earlier we can say that:
$u_i(a_i,a_{-i})\geq \frac{V(J_F')}{|J_F'|}\geq \frac{V(J^{OPT})-V(J(a))}{n-m}$.
So for any agent $i$ we have successfully shown that $u_i(a_i,a_{-i})\geq \frac{V(J^{OPT})-V(J(a))}{n-m}$.

**4.3**
Consider any PNE. We can use the result from the problem: $u_i(a_i,a_{-i})\geq \frac{V(J^{OPT})-V(J(a))}{n-m}$. Sum over all $n$ to determine a bound on the welfare. $W(a)=\sum_{i=1}^n u_i(a_i,a_{-i})\geq n*(\frac{V(J^{OPT})-V(J(a))}{n-m})$. We know that $W(a)=V(J(a))$ so we can simplify to $(2n-m)W(a)\geq n*V(J^{OPT})$. So $W(a)\geq \frac{n*V(J^{OPT})}{2n-m}$. We can use this result to directly bound $PoA_{PNE}$. 
$PoA_{PNE}\leq \frac{V(J^{OPT})}{\frac{n*V(J^{OPT})}{2n-m}}$. And the RHS $\frac{V(J^{OPT})}{\frac{n*V(J^{OPT})}{2n-m}}=2-m/n$. We know $m>0$ since $a$ selects at least one city, and thus we can simplify to $PoA_{PNE}\leq 2-1/n$. Thus we have shown the desired bound on $PoA_{PNE}$.

**4.4** 
We want to demonstrate that this bound cannot be improved by very much in general. We want to show that constructing a market sharing game with $n$ players will result in a $PoA_{PNE}$ quite close to our bound. Specifically, within some $\epsilon$ >0 of our bound. So we want to construct a game such that $PoA_{PNE}=2-1/n-\epsilon$.

Let us construct a scenario where the number of teams equals the number of cities, so there are $n$ cities and $n$ teams. Set the value of the cities as $v_1=n$ and $v_2=v_3=...=v_n=1-\alpha$ for some $\alpha>0$. 

There are the same number of teams as cities, so the optimal value occurs when each team chooses a seperate city. We can say $V(J^{OPT})=n+(1-n)(1-\alpha)$. We can show that if all teams use the pure strategy of choosing city 1 this is a NE. Call this action profile $\mathcal{A}$.

Consider an arbitrary team $i$ under this action profile $\mathcal{A}$. The expected value of choosing the first city is $n/n=1$. Leaving to go to city two, despite removing all the competition, results in utility $1-\alpha$. Thus if $\alpha$ is positive then the team should stay at city 1. And symmetrically this is true for all teams. So we have showed this is a NE. 

We can find the $PoA$ for this game: $PoA_{PNE}=\frac{V(J^{OPT})}{V(J(a))}=\frac{n+(n-1)(1-\alpha)}{n}=2-1/n-\alpha(n-1)/n$. And plugging in our definition of $\alpha$ this equals $2-1/n-\epsilon$. Therefore we have constructed a game where $PoA_{PNE}$ is arbitrarily close to $2-1/n$, to a constant $\alpha$ which is only restrained by $\alpha>0$. Therefore we can be confident that the $2-1/n$ bound is tight.