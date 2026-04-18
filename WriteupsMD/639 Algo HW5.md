Sam Zarr, Collaborated with Merlin Morton
## **Problem 1** One-sided matching
There are $n$ agents who each bring a good for trade. Each agent $i$ has her preferences $p_i$, i.e. a *strict* total ordering over the $n$ goods brought by all agents. If $i$ prefers $j$'s good to $k$'s, we write $j\succ_i k$. An allocation is a bijection $\pi : [n] \to [n]$. If $\pi(i)=j$, it means $j's$ good was allocated to $i$.
A mechanism for trading asks agents to report their bids $\{b_i\}_{i=1}^{n}$ (preference ordering) and computes an allocation. Recall the top-trading cycles (TTC) algorithm we discussed in class.

**1.1:** (*Termination*) Show that TTC terminates in a finite number of steps.

Before the while loop $S_t$ holds a list of all $n$ agents. Let us consider an arbitrary run of the while loop. By condition we have $|S_t|>0$. The directed graph $G_t$ has a vertex for each of the as yet unassigned agents. There is a single edge from each vertex to some vertex in the graph. We proved in homework 0 problem 7 that a graph with exactly one outgoing edge from each vertex must have at least one directed cycle. Thus $G_t$ has a directed cycle. Each agent associated with a vertex in the cycle is assigned a good and removed, and we have $|S_{t+1}|<|S_t|$. We have shown that with every iteration of the while loop the size of the set $|S_t|$ decreases. The size of $S_t$ is $n$. Therefore the condition of the while loop will be fulfilled after at most $n$ steps and the while loop will terminate. Thus the algorithm will terminate in a finite number of steps.

**1.2:** (*Individual rationality*) Show that TTC returns an individually rational allocation. 

That is, for all agents $i$, regardless of the bids $b_{-i}$ submitted by the other agents, we have $\pi(i)\succeq_i i$ if the agent $i$ truthfully reports $b_i=p_i$. 
Consider an agent. At the first step their own good is in $S_t$. Assuming their good is in $S_t$, for each iteration of the while loop there are two cases: the agent is assigned a good or they are not assigned. If the agent is assigned a good then they are assigned their reported most preferred remaining good. This is either their own good or a good they prefer to their own good (as long as their reported preferences are truthful). If the agent is not assigned a good then their good is not removed and will be present for the next iteration $S_{t+1}$. We know the algorithm terminates, meaning the agent is assigned a good. Thus they must have been assigned either their original good or a more preferred good.

**1.3:** (*Pareto-efficient*) An allocation $\pi$ is Pareto-efficient if no subset of agents can exchange the goods allocated to them so that all of them obtain a more preferred good. Formally, we say that an allocation $\pi'(\neq \pi)$ Pareto-dominates another allocation $\pi$ if for all $i\in \{j; \pi(j)\neq \pi'(j)\}$, we have $\pi'(i)\succ_i \pi(i)$. An allocation $\pi$ is Pareto-efficient if there is no allocation that Pareto-dominates $\pi$. Show that, when all agents report truthfully, TTC returns a Pareto-optimal allocation.

We prove by induction on the number of loop iterations that the allocation $\pi$ by the TTC algorithm is Pareto-efficient.
IH: At iteration $k,0<k$ the set of already assigned agents and goods is Pareto efficient.
Base case $k=1$: each agent get's their top choice. Thus $\pi_1$ is Pareto-efficient.
Inductive case: For arbitrary $k=n$ assume $\pi_n$ is Pareto-efficient. We wish to show $\pi_{n+1}$ is Pareto-efficient. We know that $\pi_n$ is Pareto-efficient and that the set of the incoming assignments are Pareto-efficient (because they form strict preference cycles). Note that all agents assigned by iteration $n$ prefer an agent also assigned by iteration $n$ to any agent assigned in iteration $n+1$. Consider the directed graph $G=(V,E)$ where $V$ contains a vertex for each assigned agent and $E$ contains an edge from each agent to every agent/item they prefer to their assigned item. There exists an improving trade sequence iff there is a cycle of preferences in $G$. There are no cycles involving only agents assigned by iteration $n$ by IH. There are no cycles involving only agents added in iteration $n+1$ because that set is Pareto-efficient. And there are no cycles involving vertices from both because there are no edges from agents assigned by iteration $n$ to agents not assigned by iteration $n$. Thus there are no cycles in $G$. Therefore $\pi_{n+1}$ is Pareto-efficient.

**1.4:** (*DSIC*) Show that the TTC algorithm is DSIC. That is, regardless of the bids $b_{-i}$ submitted by the other agents, the best strategy for an agent is to report $b_i=p_i$.

We show that TTC is DSIC by showing that an agent cannot get a more preferred good by reporting something other than $b_i=p_i$. First, note that keeping the bids $b_{-i}$ constant the set of vertices $V_t$ and edges $E_t$, excluding the edge for agent $i$, is invariant on $b_i$ until the loop iteration that agent $i$ is assigned a good. Say round $t$ is the loop iteration where the algorithm assigns a good when $b_i=p_i$. We divide the proof to show that if the agent bids $b_i\neq p_i$ the algorithm does not assign agent $i$ to a more preferred good before round $t$, or on round $t$/after round $t$.
Assume for contradiction that there is some bid $b_i'$ that would result in a more preferred good $k$ so that $\pi(b_i')=k$ and $\pi(b_i')\succ \pi(b_i)$ assigned before round $t$. Then regardless of $b_i$ agent $i$ is in some almost-cycle that would be completed if agent $i$ claimed to most prefer some specific good $k$. However, if such an almost-cycle did exist, then when bidding $b_i$ the assigned good would be $k$, which is a contradiction. This follows from the fact that if an almost-cycle involving agent $i$ forms it does not change until agent $i$ completes some cycle and is assigned a good. This fact is powerful: it implies that for a fixed $b_{-i}$ which creates an almost-cycle involving agent $i$ then agent $i$ is guaranteed a good at least as preferable as any good in the almost-cycle.
On round $t$ the most preferred remaining good is that which is assigned to agent $i$ with truthful preferences. And after round $t$ there are only even worse options left. Therefore an arbitrary agent cannot be assigned a better good by reporting untruthful preferences $b_i$ instead of the truthful $p_i$, on any iteration of the loop, making this algorithm DSIC.

**1.5:** (*Uniqueness*) Indicate if the following statement is true or false: *When all agents report truthfully, the TTC allocation is the* unique *allocation that is both individually rational and Pareto-efficient.* If true, provide a proof. If false, provide a counterexample.
False. Consider the example of three agents $(A, B, C)$ with preferences and goods:
$A: (z\succ y \succ x)$ has $x$
$B: (x\succ y \succ z)$ has $y$
$C: (x\succ y \succ z)$ has $z$
There are multiple allocations that are individually rational and Pareto-efficient. Specifically: $A\gets z, B\gets x, C\gets y$ and $A\gets z, B\gets y, C\gets x$ are both individually rational and Pareto-efficient.

**1.6:** (*Reading exercise on kidney exchange*) Read Section 1 of TRA Lecture 10, available at https://timroughgarden.org/f13/1/110.pdf

## **Problem 2** Properties of fair resource allocation and Max-min fairness

In this question, you will prove some properties about fair sharing and the max-min fairness (MMF) algorithm that we discussed, but did not prove, in class.

**2.1:** (*Any Pareto-efficient allocation has zero resource loss.*) First let us recall the definition of Pareto-efficiency of a resource allocation $x\in \mathbb{R}^n$, where $\sum_{i=1}^n x_{i}\leq 1$. An allocation $x$ is said to be Pareto-dominated by another allocation $x'$ if $\tilde{u}_{i}(x_{i}')\geq \tilde{u}_{i}(x_{i})$ for all $i\in [n]$, and $\tilde{u}_{j}(x_{j}')>\tilde{u}_{j}(x_{j})$ for some $j\in[n]$. An allocation $x$ is said to be Pareto-efficient if no other allocation Pareto-dominates $x$.
Additionally, recall the definition of the resource loss $\ell(x)=\min(\ell^{\text{ud}}(x),\ell^{\text{or}}(x)+\ell^{\text{ur}}(x))\geq 0$, where $\ell^{ur}(x)=1-\sum_{i=1}^n x_{i}$ are the unallocated resources, $\ell^{or}(x)=\sum_{i=1}^n (x_{i}-d_{i})^+$ are the resources allocated over an agent's demand, and $\ell^{ud}(x)=\sum_{i=1}^n(d_{i}-x_{i})^+$ is the unmet demand of the agents.
Assume that agent utilities are *strictly* increasing up to the demand for all $i$. That is, for all agents $i$ we have $\tilde{u}_{i}(x_{i})=\tilde{u}_{i}(d_{i})$ for all $x_i>d_i$ and $\tilde{u}_{i}(x_{i})<\tilde{u}_{i}(x_{i}')$ for all $x_i<x_i'$ such that $x_i<x_i'\leq d_i$. In class we saw that if $\ell(x)=0$ for an allocation $x$, then $x$ is Pareto-efficient.
Show that if the allocation $x$ is Pareto-efficient, then $\ell(x)=0$.

Assume that $x$ is Pareto-efficient. We wish to show that $\ell(x)=0$. If $\ell^{\text{ud}}=0$ then $\ell(x)=0$. So take the case that $\ell^{\text{ud}}>0$. That is, some agent $k$ has unmet demand. If there was some unallocated resources then an $x'$ could be constructed which gives those resources to $k$. This $x'$ Pareto-dominates $x$. But by assumption $x$ is Pareto-efficient so there cannot be unallocated resources, i.e. $\ell^{\text{ur}}=0$. Similarly, if there was some agent that got allocated resources above her demand then an $x'$ could be constructed where those extra resources are transferred to agent $k$, and this $x'$ would Pareto-dominate $x$. Therefore there cannot be allocated resources above demand for any agent, i.e. $\ell^{\text{or}}=0$. In the case where $\ell^{\text{ud}}>0$ we have found that $\ell^{\text{ur}}=0$ and $\ell^{\text{or}}=0$. Thus $\ell(x)=0$ in all cases.

**2.2:** (*Overstating your resource demand does not help in MMF.*) Recall the DSIC proof for the Max-min fairness mechanism $M^{\text{MMF}}$. Fix the bids (reported demands) $b_{-i}$ of all agents except $i$ and the true demand $d_i$ of agent $i$. In class we showed that under-stating the demand can hurt the agent, i.e. if agent $i$ reported $b_i<d_i$, then $u_i(b_i,b_{-i};M^{\text{MMF}})\leq u_{i}(d_{i},b_{-i};M^{MMF})$. Here, $u_{i}(b; M)=\tilde{u}_{i}(x_{i}(b;M))$, where $x_i(b;M)$ is the allocation returned to agent $i$ by a mechanism $M$ when the bids are $b$.
Show that over-stating the demand does not help the agent in MMF, i.e. if she reported $b_i>d_i$, then $u_i(b_i,b_{-i};M^{\text{MMF}})= u_{i}(d_{i},b_{-i};M^{MMF})$.

In class we observed that fixing the bids $b_{-i}$ there exists some value $\tilde{x}_{i}$ such that, for all $b_{i}\geq \tilde{x}_{i}$ agent $i$ is allocated $\tilde{x}_{i}$. This motivates splitting the proof into two cases.
Case $\tilde{x}_{i}\leq d_{i}$:
In this case the allocation for any bid $b_{i}'\geq d_{i}$ will result in an allocation of exactly $\tilde{x}_{i}$. Thus there is no advantage to bidding a value greater than $d_{i}$.
Case $\tilde{x}_{i}> d_{i}$:
In this case the allocation for any bid $b_{i}'\geq d_{i}$ will result in an allocation of at least $d_{i}$ and thus maximum utility. Thus there is no advantage bidding a value greater than $d_{i}$.
In both cases bidding more than $d_{i}$ never leads to higher utility. Thus in general over-stating demand does not help the agent in MMF.

## **Problem 3** Mechanisms for resource allocation
Recall the setting for fair resource allocation, where we have $n$ agents sharing a resource of size $1$. Each agent has a demand. User $i$'s utility increase up to her demand $d_i$, but does not increase thereafter. Let us assume that all agents have an equal endowment, i.e. $e_{i}=\frac{1}{n}$ for all $i$. In this question, we will look at he following four policies and determine if they satisfy our required desiderata for a fair resource allocation mechanism.
1. **Equal Split ($M^{\text{ES}}$):** $M^{\text{ES}}$ simply allocates $\frac{1}{n}$ resources to each agent, regardless of the reported demands.
2. **Proportional to reported demand ($M^{\text{PD}}$):** $M^{\text{PD}}$ allocates proportional to the bids (reported demands). That is, $x_{i}=\frac{b_{i}}{\sum_{j=1}^n b_{j}}$.
3. **Max-Min Fairness ($M^{\text{MMF}}$):** $M^{\text{MMF}}$ follows the max-min fairness policy we discussed in class.
4. **Minimum Demand First ($M^{\text{MDF}}$):** $M^{MDF}$ chooses the agent with the smallest bid $b_i$ (breaking ties arbitrarily), and allocates $b_i$ to that agent. It proceeds in this fashion until no resources are left. We can describe it formally via the following algorithm.
---
**Algorithm 2** $M^{\text{MDF}}$

---
$$
\begin{align*}
&\textbf{Given:}\text{ bids} \{b_{i}\}_{i=1}^n \\
&x_{i}\gets 0 \text{ for all } i\in[n]. \\
&r\gets 1. \\
&\textbf{for }i\text{ in ascending order of }b_{i} \textbf{ do} \\
&\ \ \ \ \ \ \ \textbf{If } b_{i}<r: \\
&\ \ \ \ \ \ \ \ \ \ \ x_{i}\gets b_{i}. \ \ \ \ \ r\gets r-b_{i}. \\
&\ \ \ \ \ \ \ \textbf{Else } \\
&\ \ \ \ \ \ \ \ \ \ \ x_{i}\gets r. \ \ \ \ \textbf{Break} \\
&\textbf{end for}
\end{align*}
$$
---
Fill out the following table indicating if the policies satisfy ($\textbf{✓}$) or do not satisfy ($\textbf{✗}$) the three desiderata: efficiency, individual rationality (IR), and dominant-strategy incentive compatibility (IC). If you indicate $\textbf{✗}$, you need to provide a counter-example, choosing specific values for the number of agents $n$, the true demand $\{d_{i}\}_{i}$, and bids $\{b_{i}\}_{n}$ and show that the property is not satisfied. If you indicate $\textbf{✓}$, you should provide a proof/explanation.

| **Policy**     | $M^{\text{ES}}$  | $M^{\text{PD}}$  | $M^{\text{MMF}}$ | $M^{\text{MDF}}$  |
| -------------- | ---------------- | ---------------- | ---------------- | ----------------- |
| **Efficiency** | (1) $\textbf{✗}$ | (4) $\textbf{✓}$ | (7) $\textbf{✓}$ | (10) $\textbf{✓}$ |
| **IR**         | (2) $\textbf{✓}$ | (5) $\textbf{✗}$ | (8) $\textbf{✓}$ | (11) $\textbf{✗}$ |
| **DSIC**       | (3) $\textbf{✓}$ | (6) $\textbf{✗}$ | (9) $\textbf{✓}$ | (12) $\textbf{✗}$ |
(1) $M^{\text{ES}}$ is not efficient. Given.
(2) $M^{\text{ES}}$ is IR. Each agent gets exactly what they came in with.
(3) $M^{ES}$ is DSIC. The allocation is invariant on the bids. Thus any bid is a dominant strategy, including truthful bidding.
(4) $M^{\text{PD}}$ is efficient. Either all agents get at least their bid or no agent gets their bid. Thus there cannot be a scenario where one agent gets more than their bid while another agent gets less.
(5) $M^{\text{PD}}$ is not IR. Consider the case with two agents and $b_{1}=d_{1}=0.2$ and $b_{2}=d_{2}=1$. Then, agent $1$ is allocated less than $0.2$, which is significantly less than her $0.5$ endowment.
(6) $M^{\text{PD}}$ is not DSIC. Consider the case with two agents and $d_{1}=0.2$ and $d_{2}=1$. If both agents are truthful neither fulfills their demand. If agent $2$ is truthful while agent $1$ instead bids excessively ($b_{1}=100$) then agent $1$ will fulfill her demand. 
(7) $M^{\text{MMF}}$ is efficient, as we saw in class.
(8) $M^{\text{MMF}}$ is IR. Given.
(9) $M^{\text{MMF}}$ is DSIC, as we saw in class.
(10) $M^{\text{MDF}}$ is efficient. $M^{\text{MDF}}$ never assigns an agent more than their bid. So the only way $M^{\text{MDF}}$ could be inefficient is if there is extra resource left unallocated after the algorithm terminates and an agent hasn't received at least their bid. However, the algorithm only terminates if all agents have been allocated their bid or there are no resources remaining.
(11) $M^{\text{MDF}}$ is not IR. Consider the case with two agents and $b_{1}=d_{1}=0.9$ and $b_{2}=d_{2}=1$. If $M^{\text{MDF}}$ runs agent $1$ will receive $0.9$ and agent $2$ will receive $0.1$. Agent 2 receives significantly less than their initial $0.5$ and less than their desire/bid of $1$.
(12) $M^{\text{MDF}}$ is not DSIC. Consider the case from (11). If agent $2$ instead undercuts agent $1$ and bids $0.8$ then agent $2$ will receive $0.8$. And if agent $1$ truthfully bids $1$ she receives an allocation of only $0.1$.


## **Problem 4** Deriving the VCG mechanism
In this question, you will derive the VCG mechanism for two problems. You will work with the following set up.
**Set up.** Let $\Omega$ be a set of outcomes. There are a set of $n$ agents, who each have a valuation function $v_i: \Omega\to \mathbb{R}_{+}$. Here $v_i(\omega)$ denotes the value agent $i$ has for an outcome $\omega\in \Omega$. Let $\mathcal{V}=\{f:\Omega\to \mathbb{R}_{+}\}$ denote all possible agent valuation functions. We will assume that the mechanism designer's valuation is zero for all outcomes. A mechanism $M$ is a process to solicit bids $b=\{b_i\}_{i=1}^n$, where $b_i\in \mathcal{V}$, and choose an outcome $\omega(b; M)$ and a payment vector $p(b; M)$ based on the submitted bids.
**The VCG mechanism**. Let $W(\omega)=\sum_{i=1}^nb_{i}(\omega)$ be the reported social welfare and let $W_{-i}(\omega)=\sum_{j\neq i}b_{j}(\omega)$ be the reported social welfare without agent $i$. The VCG mechanism $M^{\text{VCG}}$ stipulates that we choose the outcome which maximizes $W$, i.e. $\omega(b; M^{\text{VCG}})=\arg\max_{\omega\in\Omega}W(\omega)$. The payment for each agent is the externality her presence causes to the others, i.e., $p_{i}(b;M^{\text{VCG}})=\max_{\omega\in\Omega}W_{-i}(\omega)-W_{-i}(\omega(b;M^{\text{VCG}}))$.
**4.1:** (*Single-item auctions*) In a single item auction, a auctioneer has a single item that he wishes to sell. There are $n$ buyers who each have a private value $\tilde{v}_{i}\in \mathbb{R}_{+}$ for the item. The auctioneer will solicit bids $\tilde{b}_{i}\in \mathbb{R}_{+}$ from each buyer, choose a winner, and charge each buyer some payment.
Specify the space of outcomes $\Omega$, the valuation functions $v_{i}$ and bid functions $b_{i}$ for this problem and derive the VCG mechanism. Show that this is the same as the second-price (Vickrey) auction.
The set of feasible outcomes are $\Omega=[n]$. The valuation functions $v_{i}$ map from an outcome to a real number, $v_{i}:\omega\to \mathbb{R}_{+}$. The bid functions map from an outcome to a real number, $b_{i}: \Omega\to \mathbb{R}_{+}$. For each agent $i \in \{1, \dots, n\}$, given their reported scalar bid $\tilde{b}_i$, we define: 
$$
b_i(\omega) = \begin{cases} \tilde{b}_i & \text{if } \omega = i \\ \\
 0 & \text{if } \omega \neq i \end{cases}
$$
Similarly, the valuation functions $v_i: \Omega \to \mathbb{R}_+$ are defined based on the private values $\tilde{v}_i$:
$$
v_i(\omega) = \begin{cases} \tilde{v}_i & \text{if } \omega = i \\ \\
 0 & \text{if } \omega \neq i \end{cases}
$$
Now we derive the VCG mechanism. First we find the chosen outcome. If the bids are truthful, the VCG mechanism will choose $\omega(v; M)=\arg\max_{\omega}W(\omega)$. Where $W(\omega)$ is the social welfare. And we have $W(\omega)=\sum_{i=1}^nb_{i}(\omega)=(b_{\omega})+\sum_{i\neq \omega}b_{i}=b_{\omega}+0=b_{\omega}$. So choosing the outcome requires finding: $\arg\max_{\omega}W(\omega)=\arg\max_{\omega}b_{\omega}$. Therefore the mechanism will choose to give the item to the highest bidder.
Next we find the payments of each agent. We have:
$$
p_{i}=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}b_{j}(\omega^*)
$$
If player $i$ wins the auction we have:
$$
p_{i}=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}0
$$
We can see that $p_{i}$ is the highest private bid by a player other than $i$, i.e. the second highest bid. If player $i$ does not win the auction we have:
$$
\begin{align*}
p_{i}&=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}b_{j}(\omega^*) \\
p_{i}&=b_{\omega^*}-b_{\omega^*} \\
p_{i}&=0
\end{align*}
$$
In the second-price auction the outcome is that the winner of the auction is the highest bidder. The payment of the highest bidder is the second highest bid and the payment of every other agent is $0$. The choice of outcome and the payments are identical to the auction we have derived. Therefore the mechanisms are equivalent.

**4.2:** (*Online advertising*) An advertising platform (mechanism designer) has $K$ ad slots with publicly known click through rates $c_{1}\geq c_{2}\geq \dots\geq c_{K}$. The clickthrough rate of a slot is the (average) number of times an ad in that slot gets clicked in that slot (per unit time interval). There are $n(>K)$ advertisers (agents), who each have a private value $\tilde{v}_{i}\in \mathbb{R}_{+}$ for a single click of an ad. That is, if advertisers $i\in[n]$ is placed in a slot $k\in[K]$, the value she derives is $\tilde{v}_{i}c_{k}$. The advertising platform will solicit bids $\tilde{b}_{i}\in \mathbb{R}_{+}^{n}$ representing the value derived from a click from the advertisers. It will then allocate exactly one advertiser to each slot which we can write as $\omega(\omega_{1},\dots,\omega_{k})$ where $\omega_{k}\in[n]$ is the advertiser assigned to slot $k$ and $w_{j}\neq w_{k}$ for $j\neq k$. Finally, it will charge payments $p\in \mathbb{R}^n$.
Specify the space of outcomes $\Omega$, the valuation function $v_{i}$ and bid functions $b_{i}$ for this problem and derive the VCG mechanism.

The set of feasible outcomes is any ordered list of size $K$ that is a permutation of a subset of $[n]$. Denote $\Omega=\{[a_{1},a_{2},\dots,a_{K}]:(\forall i \ a_{i}\in [n])\land (\forall i \forall j \ i\neq j\implies a_{i}\neq a_{j})\}$. The valuation functions $v_{i}$ map from an outcome to a real number, $v_{i}:\omega\to \mathbb{R}_{+}$. The bid functions map from an outcome to a real number, $b_{i}: \Omega\to \mathbb{R}_{+}$. For each agent $i \in \{1, \dots, n\}$, given their reported scalar bid $\tilde{b}_i$ and clickthrough rate of the slot agent $i$ is given ($c_{k}$), we define: 
$$
b_i(\omega) = \begin{cases} \tilde{b}_i c_{k} & \text{if } i\in\omega \\ \\
 0 & \text{else} \end{cases}
$$
Similarly, the valuation functions $v_i: \Omega \to \mathbb{R}_+$ are defined based on the private values $\tilde{v}_i$ and the clickthrough rate of the slot agent $i$ is assigned ($c_{k}$):
$$
v_i(\omega) = \begin{cases} \tilde{v}_i c_{k} & \text{if } i\in\omega \\ \\
 0 & \text{else} \end{cases}
$$
Now we derive the VCG mechanism. First we find the chosen outcome. If the bids are truthful, the VCG mechanism will choose $\omega(v; M)=\arg\max_{\omega}W(\omega)$. Where $W(\omega)$ is the social welfare. And we have $W(\omega)=\sum_{i=1}^nb_{i}(\omega)=\sum_{i=1}^{k}b_{\omega_{i}}(\omega)=\sum_{i=1}^k \tilde{b}_{\omega_{i}}c_{i}$. Choosing the outcome requires finding: $\arg\max_{\omega}W(\omega)=\arg\max_{\omega}\sum_{i=1}^k \tilde{b}_{\omega_{i}}c_{i}$. We can view this as the dot product of $c_{i}$ and a bid vector where each element of the bid vector is $\tilde{b}_{i}$ for some $i$, with no repeats. Because $c_{i}$ is strictly decreasing with respect to $i$ it is clear that maximizing this dot product requires placing the bids in this bid vector from largest to smallest. That is, the largest bid gets the highest click rate slot, the second largest bid the second highest click rate slot, and so on until all $k$ slots are filled.
Next we find the payments of each agent. We have:
$$
p_{i}=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}b_{j}(\omega^*)
$$
If player $i$ does not get any slot then the outcome without player $i$ is identical:
$$
p_{i}=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}b_{j}(\omega^*)=0
$$
If player $i$ is given some slot then. For simplicity assume w.l.o.g. that agent $i$ has the $i$'th biggest $\tilde{b}_{i}$ so that agent $i$ is given slot $i$ in $w^*$:
$$
\begin{align*}
p_{i}&=\left[ \max_{\omega\in\Omega}\sum_{j\neq i}b_{j}(\omega) \right]-\sum_{j\neq i}b_{j}(\omega^*) \\
&=\left[\sum_{j=1}^{i-1}\tilde{b}_{j}c_{j} +\sum_{j=i}^k \tilde{b}_{j+1}c_{j} \right]- \left[ \sum_{j=1}^{i-1}\tilde{b}_{j}c_{j}+\sum_{j=i+1}^k \tilde{b}_{j}c_{j} \right] \\
&=\sum_{j=i}^k \tilde{b}_{j+1}c_{j}-\sum_{j=i+1}^{k}\tilde{b}_{j}c_{j} \\
&=\sum_{j=i}^k \tilde{b}_{j+1}c_{j}-\sum_{j=i}^{k-1}\tilde{b}_{j+1}c_{j+1} \\
&=\tilde{b}_{k+1}c_{k}+\sum_{j=i}^{k-1} \tilde{b}_{j+1}(c_{j}-c_{j+1})
\end{align*}
$$
If we define $c_{k+1}=0$ then we can simplify further:
$$
\begin{align*}
p_{i}&=\tilde{b}_{k+1}c_{k}+\sum_{j=i}^{k-1} \tilde{b}_{j+1}(c_{j}-c_{j+1}) \\
&=\tilde{b}_{k+1}(c_{k}-c_{k+1})+\sum_{j=i}^{k-1} \tilde{b}_{j+1}(c_{j}-c_{j+1}) \\
&=\sum_{j=i}^{k} \tilde{b}_{j+1}(c_{j}-c_{j+1})
\end{align*}
$$
This payment is intuitive. When $i$ is removed lower paying bidders will have to take her place. The best way to do this is shifting each bidder with a slot less valuable than the newly opened slot to the next most valuable slot.


## **Friends of VCG**
**5.1:** (*Groves mechanism, Affine maximizer auctions*) Consider the setting under the paragraph **Set up** in problem 4. Let us consider the following mechanism, which is closely related to the VCG mechanism. First define a reported affine welfare function $W^{\alpha,\beta}(\omega)=\sum_{j=1}^n \alpha_{j}b_{j}(\omega)+\beta(\omega)$, where $\alpha_{i}\in \mathbb{R}_{+}$ and $\beta: \Omega\to \mathbb{R}$. Similarly define $W_{-i}(\omega)=\sum_{j\neq i}\alpha_{j}b_{j}(\omega)+\beta(\omega)$ to be the reported affine social welfare without agent $i$. Finally, for each $i\in[n]$, let $h_{-i}: \mathcal{V}^{n-1}\to \mathbb{R}_{+}$ be an arbitrary function of all bids except for $i$.
Consider a mechanism $M^{\alpha,\beta,h}$ which chooses an outcome to maximize the reported affine welfare, i.e. $\omega(b;M^{\alpha,\beta,h})=\arg\max_{\omega\in \Omega}W^{\alpha,\beta}(\omega)$. The payment for each agent is,
$$
p_{i}(b;M^{\alpha,\beta,h})=\frac{1}{\alpha_{i}}(h_{-i}(b_{-i})-W_{-i}(\omega(b;M^{\alpha,\beta,h})))
$$
Show that this mechanism is DSIC.

Unless otherwise noted the mechanism is assumed to be $M^{\alpha,\beta,h}$. We need to show $u_{i}(v_{i},b_{-i})\geq u_{i}(b_{i},b_{-i})$ for all $b_{i},b_{-i}$. Fix the reports $b_{-i}$ of others. First, suppose $i$ reports truthfully. Then the chosen allocation is
$$
\begin{align*}
\omega(v_{i},b_{-i})&=\arg\max_{\omega\in \Omega}W^{\alpha,\beta}(\omega) \\
&=\arg\max_{\omega\in \Omega}\sum_{j=1}^n \alpha_{j}b_{j}(\omega)+\beta(\omega) \\
&\triangleq \omega_{1}
\end{align*}
$$
And the payment for $i$ is
$$
\begin{align*}
p_{i}(b)&=\frac{1}{\alpha_{i}}(h_{-i}(b_{-i})-W_{-i}(\omega_{1}(b))) \\
&=\frac{1}{\alpha_{i}}(h_{-i}(b_{-i})-\sum_{j\neq i}\alpha_{j}b_{j}(\omega_{1})+\beta(\omega_{1}))
\end{align*}
$$
So $i$'s utility is
$$
\begin{align} u_{i}(v_{i},b_{-i})&=v_{i}(\omega_{1})-p_{i}(v_{i},b_{-i}) \notag \\ &= v_{i}(\omega_{1}) - \frac{1}{\alpha_{i}}\left(h_{-i}(b_{-i}) - W_{-i}(\omega_{1})\right) \notag \\ &= v_{i}(\omega_{1}) - \frac{1}{\alpha_{i}}h_{-i}(b_{-i}) + \frac{1}{\alpha_{i}} \left( \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{1}) + \beta(\omega_{1}) \right) \notag \\ &= \frac{1}{\alpha_{i}} \left( \alpha_{i} v_{i}(\omega_{1}) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{1}) + \beta(\omega_{1}) - h_{-i}(b_{-i}) \right) \notag \\ &= \frac{1}{\alpha_{i}} \left( W^{\alpha,\beta}(\omega_{1}) - h_{-i}(b_{-i}) \right) \end{align}
$$
Now let us suppose that $i$ reports $b_{i}\neq v_{i}$. Then the mechanism chooses
$$
\begin{align}
\omega(b_{i},b_{-i})&=\arg\max_{\omega\in \Omega}W^{\alpha,\beta}(\omega) \\
&=\arg\max_{\omega\in \Omega}\sum_{j=1}^n \alpha_{j}b_{j}(\omega)+\beta(\omega) \\
&\triangleq \omega_{2}
\end{align}
$$
Then $i$'s payment is:
$$
p_{i}(b_{i},b_{-i}) = \frac{1}{\alpha_{i}} \left( h_{-i}(b_{-i}) - \left( \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{2}) + \beta(\omega_{2}) \right) \right)
$$
And $i$'s utility is:
$$
\begin{align}
u_{i}(b_{i},b_{-i})&= v_{i}(\omega_{2}) - p_{i}(b_{i},b_{-i}) \\
&= v_{i}(\omega_{2}) - \frac{1}{\alpha_{i}} \left( h_{-i}(b_{-i}) - \left( \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{2}) + \beta(\omega_{2}) \right) \right) \\
&= \frac{1}{\alpha_{i}} \left( \alpha_{i} v_{i}(\omega_{2}) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{2}) + \beta(\omega_{2}) - h_{-i}(b_{-i}) \right)
\end{align}
$$
To show $u_{i}(v_{i},b_{-i}) \geq u_{i}(b_{i},b_{-i})$, we compare the two expressions. Since $\alpha_i > 0$, we only need to compare the terms inside the parentheses:
$$
\left( \alpha_{i}v_{i}(\omega_1) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{1}) + \beta(\omega_{1}) - h_{-i}(b_{-i}) \right) \geq \left( \alpha_{i} v_{i}(\omega_{2}) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{2}) + \beta(\omega_{2}) - h_{-i}(b_{-i}) \right)
$$
The term $h_{-i}(b_{-i})$ is common to both sides and cancels out. This leaves:
$$
\alpha_{i}v_{i}(\omega_1) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{1}) + \beta(\omega_{1}) \geq \alpha_{i} v_{i}(\omega_{2}) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega_{2}) + \beta(\omega_{2})
$$
By definition, $\omega_1$ is the allocation that maximizes the expression $\alpha_{i}v_{i}(\omega) + \sum_{j \neq i} \alpha_{j} b_{j}(\omega) + \beta(\omega)$ over all $\omega \in \Omega$. Therefore, for any other allocation $\omega_2$ chosen by the mechanism (based on a non-truthful bid $b_i$), the value of this affine welfare function at $\omega_1$ must be greater than or equal to its value at $\omega_2$.

Thus, $u_{i}(v_{i},b_{-i}) \geq u_{i}(b_{i},b_{-i})$ for all $b_i$, which proves that the mechanism is DSIC.


**5.2:** (*Buyer as mechanism designer*) In the VCG mechanism we studied in class, the mechanism designer acted as a seller or platform: agents submitted bids representing how much they *valued* receiving a good or service, and the mechanism chose an outcome and charged payments to the agents. In many important settings the roles are reversed: a mechanism designer (e.g., a government agency) wishes to *procure* goods or services from a set of agents (suppliers), each of whom has a private cost for providing their service. For instance, a government may solicit bids from construction firms to build infrastructure, or a chip manufacturer may procure components from suppliers to assemble a chip. In each case, the buyer has a publicly known value for each possible combination of services and wishes to decide which agents to hire and how much to pay them so as to maximize welfare.
**Set up.** We have a set of $n$ agents (suppliers), a mechanism designer (buyer), and a set of possible outcomes $\Omega=\Omega_{1}\times\dots\times\Omega_{n}$. Here, every outcome $\omega\in\Omega$ can be written as $\omega=\{\omega_{i}\}_{i\in[n]}$, where $\omega_{i}\in\Omega_{i}$ is the outcome relevant to agent $i$. For example, when a government wishes to contract firms to build roads, $\omega_{i}$ could be the subset of roads that firm $i$ is assigned to build, and $c_{i}(\omega_{i})$ is the firm $i$'s cost for building that subset. Agent $i$ has a *cost function* $c_i:\Omega_{i}\to \mathbb{R}_{+}$, where $c_{i}(\omega_{i})$ denotes agent $i$'s cost for providing her service under outcome $\omega_{i}$; these costs are private information. Let $\mathcal{C}\subseteq \{f:\Omega_{i}\to \mathbb{R}_{+}\}$ be the space of all agent cost functions for agent $i$. The mechanism designer has a valuation function $v_{0}:\omega\to \mathbb{R}_{+}$, where $v_{0}(\omega)$ is her value for outcome $\omega$; this is publicly known. The social welfare of an outcome $\omega$ is $W(\omega)=v_{0}(\omega)-\sum_{i=1}^nc_{i}(\omega_{i})$.
In a mechanism $M=(\omega,p)$, each agent $i$ submits a bid $b_{i}\in \mathcal{C}_{i}$ representing her cost function (not necessarily truthfully). Based on the submitted bids $b=\{b_{i}\}_{i\in[n]}$m the mechanism chooses an outcome $\omega(b;M)=\{\omega_{i}(b;M)\}_{i\in{[n]}}$ and a payment vector $p(b;M)\in \mathbb{R}^n$, where $p_{i}(b;M)$ is the amount *paid to* agent $i$ by the mechanism designer. Agent $i$'s utility $u_{i}$ and the mechanism designer's utility $u_{0}$ are:
$$
u_{i}(b;M)=p_{i}(b;M)-c_{i}(\omega_{i}(b;M)), \ \ \ \ \ \ u_{0}(b;M)=v_{0}(\omega(b;M))-\sum_{i=1}^n p_{i}(b;M).
$$
Note the sign conventions compared to the setting in class: agents *receive* payments (rather than making them), utility for agents is payment minus cost (rather than value minus payment), and welfare is the buyer's value minus costs (rather than a sum of values). Note that the welfare is equal to the sum of everyone's utilities.
*Null outcome*. We assume that each $\Omega_{i}$ contains a "null" outcome $\omega_{\varnothing}$ corresponding to agent $i$ not participating (for example, in the road-building setting, $\omega_{\varnothing}$ means firm $i$ is not assigned any roads), with $c_{i}(\omega_{\varnothing})=0$ for all $i$.
**The VCG mechanism for procurement.** Each agent $i\in[n]$ submits a bid $b_{i}\in \mathcal{C}_{i}$ representing her cost function. The mechanism designer chooses the outcome $\omega^*$ that maximizes the reported welfare and *pays* each agent $i$, and amount $p_{i}$ as shown below. We have:
$$
\begin{align*}
\omega(b;M)&=\arg\max_{\omega\in\Omega}\left( v_{0}(\omega)-\sum_{i=1}^n b_{i}(\omega_{i})\right) \ \ \triangleq\omega^*. \\
p_{i}(b;M)&=\left( v_{0}(\omega^*)-\sum_{j\neq i} b_{j}(\omega_{j}^*)\right)-\max_{\omega\in\Omega; w_{i}=w_{\varnothing}}\left( v_{0}(\omega)-\sum_{j\neq i}b_{j}(\omega_{j}) \right)
\end{align*}
$$
The first term in $p_{i}$ is the reported welfare at $\omega^*$ without $i$. The second term is the maximum welfare achievable by the buyer and the other agents when $i$ does not participate $(\omega_{i}=\omega_{\varnothing})$. Thus, agent $i$ is paid the difference: how much addition welfare she creates for the rest of the system by participating.
**Properties.** Clearly, the above mechanism is efficient, in that it maximizes the welfare when all agents report truthfully. Prove that it also satisfies the following two properties.
**(a) Individual rationality (IR).** A truthful agent has non-negative utility regardless of the other's bids. That is, for all $b_{-i}\in \mathcal{C}_{-i}$, we have $u_{i}(c_{i},b_{-i};M)\geq 0$. Equivalently, the agent is always paid at least her true cost, $p_{i}(c_{i},b_{-i};M)\geq c_{i}(\omega_{i}(c_{i},b_{-i};M))$.

The utility of an agent $i$ is $u_{i}(c_{i},b_{-i};M)=p_{i}(c_{i},b_{-i};M)-c_{i}(\omega_{i}^*)$. Substituting we have:
$$
u_{i}=\left[\left( v_{0}(\omega^*)-\sum_{j\neq i}b_{j}(\omega_{j}^*) \right)-\max_{\omega\in\Omega,w_{i}=w_{\varnothing}}\left( v_{0}(\omega)-\sum_{j\neq i}b_{j}(\omega_{j}) \right)  \right]-c_{i}(\omega_{i}^*)
$$
Rearranging we have
$$
u_{i}=\left[\left( v_{0}(\omega^*)-\sum_{j\neq i}b_{j}(\omega_{j}^*) -c_{i}(\omega_{i}^*) \right)-\max_{\omega\in\Omega,w_{i}=w_{\varnothing}}\left( v_{0}(\omega)-\sum_{j\neq i}b_{j}(\omega_{j}) \right)  \right]
$$
The left term is the maximum social welfare achievable over any $\omega\in \Omega$. And the right term is the maximum social welfare over $\omega\in \Omega$ with the additional restriction that agent $i$ chooses the null outcome. To prove IR it is sufficient to prove left term$\geq$right term. This is clearly seen as the set of possibilities of the right term is a subset of the set of possibilities of thee left term. Therefore the max value of max of the left term is greater than or equal to the value of the max of the right term. Therefore $u_{i}\geq 0$ and we have **IR** as desired.

**(b) Truthfulness (DSIC).** Reporting truthfully is a dominant strategy for each agent. That is, for all $b_{i}\in \mathcal{C}_{i}$ and $b_{-i}\in \mathcal{C}_{-i}$, we have $u_{i}(c_{i},b_{-i};M)\geq u_{i}(b_{i},b_{-i};M)$.

We need to show $u_{i}(c_{i},b_{-i})\geq u_{i}(b_{i},b_{-i})$ for all $b_{i},b_{-i}$. Fix the reports $b_{-i}$ of others. First, suppose $i$ reports truthfully ($b_i = c_i$). Then the chosen outcome is
$$
\begin{align*}
\omega(c_{i},b_{-i}) &= \arg\max_{\omega\in \Omega} \left( v_{0}(\omega) - \sum_{j \neq i} b_{j}(\omega_{j}) - c_{i}(\omega_{i}) \right) \\
&\triangleq \omega_{1}
\end{align*}
$$
The payment for $i$ is
$$
\begin{align*}
p_{i}(c_i, b_{-i}) &= \left( v_{0}(\omega_1) - \sum_{j \neq i} b_{j}(\omega_{j,1}) \right) - \max_{\omega \in \Omega, \omega_i = \omega_\varnothing} \left( v_0(\omega) - \sum_{j \neq i} b_j(\omega_j) \right)
\end{align*}
$$
Let $K = \max_{\omega \in \Omega, \omega_i = \omega_\varnothing} \left( v_0(\omega) - \sum_{j \neq i} b_j(\omega_j) \right)$. Note that $K$ is independent of $i$'s report. So $i$'s utility is
$$
\begin{align}
u_{i}(c_{i},b_{-i}) &= p_{i}(c_{i},b_{-i}) - c_{i}(\omega_{i,1}) \notag \\
&= \left( v_{0}(\omega_1) - \sum_{j \neq i} b_{j}(\omega_{j,1}) - K \right) - c_{i}(\omega_{i,1}) \notag \\
&= v_{0}(\omega_1) - \sum_{j \neq i} b_{j}(\omega_{j,1}) - c_{i}(\omega_{i,1}) - K
\end{align}
$$
Now let us suppose that $i$ reports $b_{i} \neq c_{i}$. Then the mechanism chooses
$$
\begin{align}
\omega(b_{i},b_{-i}) &= \arg\max_{\omega\in \Omega} \left( v_{0}(\omega) - \sum_{j \neq i} b_{j}(\omega_{j}) - b_{i}(\omega_{i}) \right) \\
&\triangleq \omega_{2}
\end{align}
$$
Then $i$'s payment is:
$$
\begin{align*}
p_{i}(b_{i},b_{-i}) &= \left( v_{0}(\omega_2) - \sum_{j \neq i} b_{j}(\omega_{j,2}) \right) - K
\end{align*}
$$
And $i$'s utility is:
$$
\begin{align}
u_{i}(b_{i},b_{-i}) &= p_{i}(b_{i},b_{-i}) - c_{i}(\omega_{i,2}) \\
&= v_{0}(\omega_2) - \sum_{j \neq i} b_{j}(\omega_{j,2}) - K - c_{i}(\omega_{i,2}) \\
&= v_{0}(\omega_2) - \sum_{j \neq i} b_{j}(\omega_{j,2}) - c_{i}(\omega_{i,2}) - K
\end{align}
$$
To show $u_{i}(c_{i},b_{-i}) \geq u_{i}(b_{i},b_{-i})$, we compare the two expressions. The term $K$ is common to both sides and cancels out. This leaves:
$$
\begin{align*}
v_{0}(\omega_1) - \sum_{j \neq i} b_{j}(\omega_{j,1}) - c_{i}(\omega_{i,1}) \geq v_{0}(\omega_2) - \sum_{j \neq i} b_{j}(\omega_{j,2}) - c_{i}(\omega_{i,2})
\end{align*}
$$
By definition, $\omega_1$ is the outcome that maximizes the expression $\left( v_{0}(\omega) - \sum_{j \neq i} b_{j}(\omega_{j}) - c_{i}(\omega_{i}) \right)$ over all $\omega \in \Omega$. Therefore, for any other outcome $\omega_2$ chosen by the mechanism (based on a non-truthful bid $b_i$), the value of this welfare function at $\omega_1$ must be greater than or equal to its value at $\omega_2$.
Thus, $u_{i}(c_{i},b_{-i}) \geq u_{i}(b_{i},b_{-i})$ for all $b_i$, which proves that the procurement VCG mechanism is DSIC.