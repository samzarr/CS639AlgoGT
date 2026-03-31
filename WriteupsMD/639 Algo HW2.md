**Problem 1.1**
We are interested in the Coordination Game (aka Battle of the Sexes).

|       |             | Bob        |             |
| ----- | ----------- | ---------- | ----------- |
|       | Actions     | Ballet (B) | Lecture (L) |
| Alice | Ballet (B)  | (10, 7)    | (0, 0)      |
|       | Lecture (L) | (0, 0)     | (7, 10)     |

a. Compute the safe strategies for both players.
We want to find $s_{1}^*\in\mathcal{S_{1}}$ such that $u_{1}(s_{1}^*,s_{2})\geq u_{1}(s_{1},s_{2}), \forall s_1\in \mathcal{S}_{1},\forall s_{2}\in \mathcal{S}_{2}$.
Assume that player 1 goes to the Ballet with chance $x$ and the Lecture with $1-x$. And player 2 has $y$ and $1-y$. Then the expected utility for player 1 is:
$u_1(a)=10(xy)+0(x(1-y))+0((1-x)y)+7((1-x)(1-y))=10xy+7xy-7x-7y+7$.
We are interested in finding the $y$ such that $10xy+7xy-7x-7y+7$ is maximized in the worst case over values of x. This value is $y=7/17$, so for Alice the safe strategy is $s_1^*=(\frac{7}{17},\frac{10}{17})$. And since the game is symmetric the safe strategy for Bob is $s_2^*=(\frac{10}{17},\frac{7}{17})$.

b. If each player follows their safe strategy does it constitute a Nash equilibrium?
No. Alice could get higher utility with $s_{1}=(\frac{10}{17},\frac{7}{17})$. And Bob could get higher utility with $s_2=(\frac{7}{17},\frac{10}{17})$.

**Problem 1.2**
Now we are concerned with the Odd vs. Even game.

|       |         | Bob    |        |
| ----- | ------- | ------ | ------ |
|       | Actions | 1      | 2      |
| Alice | 1       | (2,-2) | (-3,3) |
|       | 2       | (-3,3) | (4,-4) |


a. Compute the safe strategies for both players.
Assume that player 1 plays 1 with chance $x$ and 2 with $1-x$. Then the expected utility for player 1 is:
$u_1(a_1,1)=2*x-3(1-x)=5x-3$.
$u_1(a_1,2)=4*(1-x)-3x=4-7x$.
By the indifference principle we can set $5x-3=4-7x$ and we find $x=7/12$.

Now assume that player 2 plays 1 with chance $x$ and 2 with $1-x$. Then the expected utility for player 2 is:
$u_2(1,a_2)=-2x+3(1-x)=-5x+3$.
$u_2(2,a_2)=3x-4(1-x)=7x-4$.
By the indifference principle we can set $-5x+3=7x-4$ and we find $x=7/12$.

So we have found that the safe strategy for both Alice and Bob is $s_i=(\frac{7}{12},\frac{5}{12})$.

b. If each player follows their safe strategy, does it constitute a NE? Explain the discrepancy with your answer in part 1b.
Yes it does. This is a zero sum game, so anything gained by one player is lost by the other. A strategy guaranteeing minimal losses coincides with maximizing expected utility, and thus both players doing this results in a NE. This follows from the minimax theorem. 


**Problem 2.1**
(*Uniqueness of potential function*) Show that the potential function is unique up to an additive constant. That is, if $\psi$ and $\widetilde{\psi}$ are potential functions of this game, then show that there exists some constant $C$ such that, for all action profiles $a$, we have $\psi(a)=\widetilde{\psi}(a)+C$. Here, $C$ may vary depending on $\psi$ and $\widetilde{\psi}$ (but not on the action profile $a$).

$\psi,\widetilde{\psi}$ are potential functions for the same game so we have
$$
\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i}), \forall i\in [n],a_{i},a_{i}'\in \mathcal{A}_{i},a_{-i}\in\mathcal{A}_{-i}
$$
$$
\widetilde{\psi}(a_i,a_{-i})-\widetilde{\psi}(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i}), \forall i\in [n],a_{i},a_{i}'\in \mathcal{A}_{i},a_{-i}\in\mathcal{A}_{-i} \\
$$
We can equate the LHS of both equations:
$$
\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=\widetilde{\psi}(a_i,a_{-i})-\widetilde{\psi}(a_i',a_{-i}), \forall i\in [n],a_{i},a_{i}'\in \mathcal{A}_{i},a_{-i}\in\mathcal{A}_{-i}
$$
And rearranging so that the terms for each action profile are together:
$$
\psi(a_i,a_{-i})-\widetilde{\psi}(a_i,a_{-i})=\psi(a_i',a_{-i})-\widetilde{\psi}(a_i',a_{-i}), \forall i\in [n],a_{i},a_{i}'\in \mathcal{A}_{i},a_{-i}\in\mathcal{A}_{-i}

$$
We have shown that difference between the potential functions is irrespective of a single player changing their action. Call the difference between potential functions $D(a):=\psi(a_i,a_{-i})-\widetilde{\psi}(a_i,a_{-i})$.

Now consider two arbitrary action profiles $a,a'$. Say the gap $g$ between $a$ and $a'$ is the number of players who do not have the same action. We will prove by induction that $D(a)=D(a')$ for any gap $g$.
Base case $g=0$.
$a$ is the same as $a'$. Thus $D(a)=D(a')$ hold trivially.
Inductive case $g=n+1$ assuming IH for $g=n$.
By IH we know there is some $a^*$ such that $D(a)=D(a^*)$ and the gap between $a^*$ and $a'$ is 1. By our result earlier that one player changing their action does not change the difference between between potential function implies that $D(a^*)=D(a')$. By transitivity $D(a)=D(a')$.
Thus we have proven that $D(a)=D(a')$ for arbitrary $a,a'$ separated by any number of actions. In general the difference $D(a)$ is a constant regardless of any two arbitrary action profiles; $D(a)=C, \forall a\in\mathcal{A}$. So for some constant $C$:
$$
\psi(a_i,a_{-i})-\widetilde{\psi}(a_i,a_{-i})=C
$$
Rearranging gives our desired result: $\psi(a_i,a_{-i})=\widetilde{\psi}(a_i,a_{-i})+C$.


**Problem 2.2**
(*Every CE is a CCE*) Prove that, in any $n$ player normal form game, every correlated equilibrium is also a coarse correlated equilibrium. 

In a CE we have:
$$
\mathbb{E}_{a\sim s}[u_{i}(a)|a_{i}]\geq \mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i}) \ | \ a_{i}]
$$
And what we want to show is that CE implies CCE, so CE implies:
$$
\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})]
$$

Consider the utility for player $i$. When all players follow $s$ we have $\mathbb{E}_{a\sim s}[u_i(a)]$. Apply the tower property of conditional probability to condition on player $i$ playing $a_i$:
$$
\mathbb{E}_{a\sim s}[u_i(a)]=\mathbb{E}_{a\sim s}[\mathbb{E}_{a\sim s}[u_i(a_{i},a_{-i}) \ | \ a_{i}]]
$$
Because $s$ is a CE, for every $a_i$ taken from $s$ the expected payoff of following the recommendation $a_i$ is greater than or equal to the payoff of taking any other action $a_i'$. So we have the inequality:
$$
\mathbb{E}_{a\sim s}[\mathbb{E}_{a\sim s}[u_i(a_{i},a_{-i}) \ | \ a_{i}]]\geq \mathbb{E}_{a\sim s}[\mathbb{E}_{a\sim s}[u_i(a'_{i},a_{-i}) \ | \ a_{i}]]
$$
Applying the tower property again, to the RHS:
$$
\mathbb{E}_{a\sim s}[\mathbb{E}_{a\sim s}[u_i(a_{i}',a_{-i}) \ | \ a_{i}]]= \mathbb{E}_{a\sim s}[u_i(a_{i}',a_{-i})]
$$
And finally substituting gives:
$$
\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_i(a_{i}',a_{-i})]
$$
Thus we have shown (in an $n$ player normal form game) every CE is also a CC.


**Problem 2.3**
(*Uniqueness of Value/NE*) Consider the following two statements about two player games. State if the statement is true or false. Support your answer with either a proof/explanation or counter examples.
(a) Every two player *general* sum game has a unique Nash equilibrium.
This is false. Consider a two player game where each player has two actions, and the payoff for each player is 0 no matter what is chosen by either player. This is clearly a general sum game. And all strategies are NE so there is not a unique NE.

(b) In every Nash equilibrium of a two player *general* sum game, player 1 has the same expected utility.
False. Consider the Stag Hunt game. There are two pure NE: both players choosing stag and both choosing Hare. The utility for player 1 is greater in the Stag equilibrium than the Hare equilibrium.

(c) Every *two* player zero sum game has a unique Nash equilibrium
False. Consider the simple game from (a) where in all cases the utility is zero and every strategy is a NE.

(d) In every Nash equilibrium of a *two* player zero sum game, player 1 has the same expected utility.
True. The minimax theorem implies that in a two player zero sum game there is an optimal utility value for each player which can always be achieved by playing a safe strategy. A strategy that results in less utility cannot be a NE because it is strictly worse than the safe strategy. A strategy that results in more utility than the safe strategy cannot be a NE. In this case the other player must be playing something other than their safe strategy to allow the first player to gain utility, and the second player can switch back to their safe strategy to regain the lost utility.
Thus all NE can only have the same utility as gained by both players playing safe strategies.


**Problem 3** Resource usage game revisited
In this question, we will study the resource usage game from Homework 0 in further detail.

There are $n$ users (players) sharing a resource of size 1. Each player can choose some amount of resource $a_i \in [0,1]$ that she wishes to use. Hence the action space is $\mathcal{A}_i=[0,1]$. For instance, if the resources are CPUs, $a_i$ indicates the fraction of CPUs used by each player. Player $i's$ utility $u_i$ is given by
$$
u_{i}(a)=u_{i}(a_{1},\dots,a_{n})=\begin{cases} a_{i}\left( 1-\sum_{j=1}^n a_{j} \right) & \text{if } \sum_{i=1}^{n}a_{i}<1, \\ 0 & \text{otherwise} \end{cases}
$$
Note that while a player generally stands to benefit by using more resources, her utility may also decrease when the total resource usage is very high. This is true in many real-world resource-sharing settings, such as shared compute clusters and telecommunication channels.
1. (*Pure Nash equilibria*) Find *all* pure NE in this game.
Consider that players $a_{-i}$ are using $k\in[0,1]$ of the resource.
Case 1: $\sum_{j\neq i} a_{j}\geq 1, \forall i$
In this situation $u_{i}(a_{i},a_{-i})=0$ for all $a_i\in \mathcal{A}_{i}$ and for all players. Thus any action for player i will result in optimal utility. That is, any action profile over the $n$ agents is a pure NE if the total usage is above $1$ and no agent can reduce it below $1$.
Case 2: there exists $i$ such that $\sum_{j\neq i} a_{j} < 1$
The utility for player $i$ is $a_{i}(1-a_{i}-k)=a_{i}-a_{i}^2-a_{i}k$. We take the derivative and assess critical points. $\frac{\ du_{i}}{da_{i}}=1-2a_{i}-k=0$. So $a_i=\frac{1-k}{2}$. Before we extrapolate from this, consider whether there exists an equilibrium at the boundary points $a_i=0$ or $a_i=1$. These can never result in a NE because in both cases utility is $0$ while non-zero utility can be achieved by setting $a_i=\epsilon$ for some small $\epsilon>0$.
The ideal action value for each player ($\frac{1-k}{2}$) is the same across all players. Thus if there are two players with different actions then at least one of them would increase their utility by choosing a value closer to $\frac{1-k}{2}$. Therefore in a pure NE all players have the same action. 
Lets consider the situation where all players including player $i$ are using the same amount of the resource $a^*$. We substitute $a^*$ into the derivate:
$$
\frac{\ du_{i}}{da_{i}}=1-2a^*-(1-n)a^*=0
$$
So $a^*=\frac{1}{n+1}$. The case where all players take action $a^*$ is the final PNE.

2. (*Price of stability*) The price of stability $\text{PoS}_{\text{PNE}}$ of this game is defined as the ratio between the welfare at the best PNE and the optimal social welfare. That is,
$$
\text{PoS}_{\text{PNE}}=\frac{\max_{a;a\text{ is a PNE}}W(a)}{\max_{a}W(a)}
$$
Show that, for this game, $\text{PoS}_{\text{PNE}}\in\mathcal{O}(\frac{1}{n})$.

First we find the optimal social welfare. Say that $n$ agents are using the resource and the total usage $k:=a_{1}+a_{2}+\dots+a_{n}$. The total utility for all agents is:
$$
a_{1}(1-k)+a_{2}(1-k)+\dots+a_{n}(1-k)=(1-k)\sum_{i=1}^na_{i}
$$
This summation is just $k$, so the total utility is $(k-k^2)$. We find the welfare is purely dependent on the amount of the resource used. The maximum occurs at $\operatorname*{arg max}{k\in[0,1]}k-k^2=\frac{1}{2}$. And the utility is $0.25$.
Now we find the welfare at the best PNE. The PNE where no agent gets utility are not good options. So we are interested in the PNE where every agent has the same utility. That is the case where all $n$ agents take action $a^*=\frac{1}{n+1}$. The total usage is this $\frac{n}{n+1}$. Plugging into our equation for welfare we find $W(a)=(\frac{n}{n+1})-(\frac{n}{n+1})^2=\frac{n}{(n+1)^2}$. We find the $\text{PoS}_{\text{PNE}}$ to be:
$$
\text{PoS}_{\text{PNE}}=\frac{4n}{(n+1)^2}=\frac{4n}{n^2+2n+1}
$$
For the complexity analysis the dominant terms are $\frac{4n}{n^2}=\frac{4}{n}$. This is $\mathcal{O}(\frac{1}{n})$.

3. (*Potential game, exercise 4.23 in KP*) Show that this is a potential game.
We wish to find $\psi$ so that $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i})$. The relevant $\psi$ which we will show is a potential function for this game is:
$$
\psi=K-\frac{K}{2}-\frac{K^2}{2}
$$
Where $K$ is the total resource usage of all players, $\sum_{i=1}^na_{i}$.
Define $S:=\sum_{j\neq  i}^na_{j}$ Suppose player $i$ switches from $a_i$ to $a_i'$. Then,
$$
\begin{align*}
&u_{i}(a_{i},a_{-i})-u_{i}(a_{i}',a_{-i}) \\
=&a_{i}(1-a_{i}-S)-a_{i}(1-a_{i}'-S) \\
=&(a_{i}-a_{i}')-(a_{i}^2-a_{i}'^2)-S(a_{i}-a_{i}')
\end{align*}
$$
And now let us consider $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})$.
$$
\begin{align*}
&\psi(a_i,a_{-i})-\psi(a_i',a_{-i}) \\
=& (a_{i}-a_{i}')-\frac{(a_{i}^2-a_{i}'^2)}{2}-\frac{(a_{i}+S)^2-(a_{i}'+S)^2}{2} \\
=& (a_{i}-a_{i}')-\frac{(a_{i}^2-a_{i}'^2)}{2}-\frac{(a_{i}^2-a_{i}'^2)+2S(a_{i}-a_{i}')}{2} \\
=& (a_{i}-a_{i}')-(a_{i}^2-a_{i}'^2)-S(a_{i}-a_{i}') \\
\end{align*}
$$
Thus $\psi(a_i,a_{-i})-\psi(a_i',a_{-i})=u_i(a_i,a_{-i})-u_i(a_i',a_{-i})$. Therefore $\psi$ is a potential function for this game, proving this is a potential game.


4. (*Convergence of best response dynamics*) Consider the following modified version of best response dynamics (BRD): on each round, instead of picking an arbitrary player who could improve her utility, we randomly sample a player who could improve her utility. Then we change her action to one which maximizes her utility, while keeping the others' actions fixed. Show that this version of BRD converges to a PNE in this game.

We cast this problem as a coordinate ascent problem maximizing our potential function $\psi$ over the coordinates of the action space of the players $\mathcal{A}_n$. We wish to show that this version of BRD is doing coordinate ascent. We must show that each update of this modified BRD increases the value of $\psi$. Consider the state of BRD at some round $r$. We randomly chose some player $i\in[n]$ who can improve their utility. The player switches from action $a_i$ to action $a_i'$. And $u_i(a_i',a_{-i})\geq u_i(a_i,a_{-i})$. By 3.3 this directly implies $\psi(a_i',a_{-i})\geq \psi(a_i,a_{-i})$. And we know the maximum value of $\psi$ is bounded by $K$, the total resource usage of all players, which cannot greatly exceed 1 while there is utility to gain for any player. Since $\psi$ is bounded and concave we know the coordinate ascent will converge to the maximum value of $\psi$. By the properties of potential functions this will be a NE.


**Problem 4** Finding an approximate NE via BRD
Consider an $n$ player potential game with potential function $\psi$. Suppose that the action space for each player has size at most $m$, i.e. $|\mathcal{A}|\leq m$. Let $\mathcal{A}=\times_{i=1}^n\mathcal{A}_i$ be the space of action profiles. In the worst case, BRD may require $n^m$ computations of best response actions. This exponential complexity can be computationally prohibitive in some settings. In this question, we will modify BRD to find an *approximate* equilibrium. 

First, we will define an $\epsilon$-approximate PNE ($\epsilon$-APNE). An action profile $a\in\mathcal{A}$ is an ($\epsilon$-APNE) if $u_{i}(a_{i},a_{-i})\geq u_{i}(a_{i}',a_{-i})-\epsilon$ for all actions $a_i'\in\mathcal{A}_i$ and for all players $i\in [n]$. That is, no player stands to gain more than $\epsilon$ by deviating from $a$.

1. (*Algorithm design*) Propose an algorithm, which takes $\epsilon$ as a parameter, and is guaranteed to return an $\epsilon$-APNE for any potential game, including games with infinite action spaces. It should require at most $\mathcal{O}(\frac{\theta}{\epsilon})$ computations of best response actions, where $\theta$ may depend on any problem parameters, the potential function, or any initial condition of your algorithm, but *not* on $\epsilon$. You need to prove that your algorithm returns an $\epsilon$-APNE and bound its computational complexity.

We present a modified form of BRD to ensure a bound on computations.
First, initialize to an arbitrary action profile $a^{0}=(a_1^{(0)},\dots,a_n^{0})\in\mathcal{A}$. The potential function has value $\psi_{0}$.
Repeat the following loop until no changes to the action profile are made:
For each player $i$ through $n$: compute the player's best response $a_i^*=\operatorname*{arg max}{x\in \mathcal{A}_i}u_i(x,a_{-i})$. If the best response gains more than $\epsilon$ utility, update the action space so player $i$ plays $a_i^*$.

If the algorithm terminates we know for all players there is no action that increases utility by at least $\epsilon$ should all other players stick to their actions. So the algorithm returns a $\epsilon$-APNE.

Now we find the runtime of our algorithm which also proves termination. 
Because this is a potential game we know that when a player increases their utility by some amount the potential function increases in utility by the same amount. Let the maximum value of the potential function be $\psi_{\text{max}}$. The minimum utility update size is $\epsilon$ so the maximum number of action updates ($K$) is bounded by:
$$
K\leq \frac{\psi_{\text{max}}-\psi_{0}}{\epsilon}
$$
If the algorithm computes $n$ best responses in a row without finding an update to perform it terminates. Thus the maximum number of best response calculations is bounded by $n*K=n(\frac{\psi_{\text{max}}-\psi_{0}}{\epsilon})$. We can thus formulate our parameter $\theta$ as:
$$
\theta=n(\psi_{\text{max}}-\psi_{0})
$$
And the total runtime of the algorithm is $\mathcal{O}(K*n)=\mathcal{O}(\frac{\theta}{\epsilon})$.

2. (*Bounding $\theta$*) Using the algorithm above, bound $\theta$ for the following games.
a. The congestion game we discussed in class. Assume there are $n$ players, $R$ edges in the road network, and let $l_{\text{max}}=\max_{r,N}l_{r}(N)$ by the maximum latency on any road. You should bound $\theta$ in terns of $n, R, l_\text{max}$.
In the congestion game our potential function is: 
$$
\psi(a)=-\sum_{e\in E}\sum_{k=1}^{N_{e}(a)}l_{e}(k)
$$
In the worst case $\psi_0=-nRl_{\text{max}}$ and $\psi_{\text{max}}=0$. So $\theta=n(0+nRl_{\text{max}})\leq n^2Rl_{\text{max}}$.

b. The consensus game we discussed in class. You should bound $\theta$ in terms of the parameters of the graph $G=(V,E)$.
In the consensus game our potential function is:
$$
\psi(a)=\sum_{(i,j)\in E}|a_{i}-a_{j}|
$$
In the worst case $\psi_0=0$ and $\psi_{\text{max}}=|E|$. So $\theta\leq |V||E|$.

c. The game in problem 3.
In problem 3 our potential function is:
$$
\psi=K-\frac{K}{2}-\frac{K^2}{2}
$$
Where $K=\sum_{i=1}^na_{i}$.
We can bound $K<1$. And in the worst case $\psi_{\text{max}}=\max_{K\in[0,1]}\psi$. We can be sure $\psi_{\text{max}}\leq \frac{1}{2}$. And in the worst case $\psi_0=0$.
So $\theta=n(\frac{1}{2}-0)\leq \frac{n}{2}$.


**Problem 5** PNE vs MNE vs CE vs CCE
Recall the load balancing game we discussed in class. There are $n=4$ players sharing $m=6$ computers. Each player should decide which of the $m$ machines to run their job on. Hence, $\mathcal{A}_i=[m]$. The load $l_j(a)$ on a machine $j$ under an action profile $a$ is the number of players on that machine, i.e. $l_j(a)=|\{i\in[n];a_i=j\}$|. The cost of player $i$ is the load of the machine she is running her job on, i.e. $c_i(a)=l_{a_i}(a)$. Let $\text{cost}(a)=\sum_{i=1}^nc_i(a)$ be the total cost.

1. (*PNE*) Identify at least one PNE in this game. What is the cost in this PNE?
There are more players than computers and each player must choose a single computer. The minimal cost is achieved when each player chooses a different computer, which is a PNE. Each player incurs a cost of $c_i=1$. And total cost $c(a)=4*1=4$. 

2. (*MNE*) Identify at least one MNE that is not a PNE. What is the expected total cost in this MNE?
A mixed NE occurs when each player minimizes their chance of landing on the same computer as another player. This is a symmetric game so an ideal action for one player is ideal for all players. Consider the strategy $s_i=(1/6,1/6,1/6,1/6,1/6,1/6), \forall i$. We will show this is a mixed NE.

Let $s_1'$ be any mixed strategy. The expected cost is $\mathbb{E}[c_{1}(s_{1}',s_{-1})]=1+\frac{1}{2}\left( \sum_{a\in s_{i}}a \right)=1+\frac{1}{2}*1=\frac{3}{2}$. The expected cost is a constant, irrespective of the strategy player 1 chooses. And no player has an incentive to switch. This is thus a NE. The cost is the sum of costs over each player, so $4*\frac{3}{2}=6$.

3. (*CE*) A cluster manager decides to allocate the machines as follows. He chooses one machine uniformly at random, and then assigns two players (also chosen uniformly at random) to this machine. The remaining two players receive their own machine, both chosen uniformly at random from the remaining five. We will show this is a CE but not a NE.

a. First show that $\mathbb{E}_{a\sim s}[c_i(a)|a_i]=3/2$.
Consider any $i\in [n]$. We know player $i$ has a $1/2$ chance of having to share, and a $1/2$ chance of having their own computer. The relevant expected cost is $\mathbb{E}_{a\sim s}[c_i(a)|a_i]=2*\frac{1}{2}+1*\frac{1}{2}=\frac{3}{2}$.

b. Next, show that for any other action $a_i'$ player $i$ may consider *after $a_i$ is revealed to her*, we have $\mathbb{E}_{a\sim s}[c_i(a)|a_i]=\frac{3}{2}$. Thereby conclude that this is a CE.
Consider a player $i$. There is again a $1/2$ chance of being in the pair and $1/2$ chance of being alone. If player $i$ is in the pair then swapping actions to $a_i'$ from $a_i$ will give a $3/5$ chance of choosing a free computer and $2/5$ chance of running into a computer that was assigned to an individual. The expected cost is thus $1+2/5=\frac{7}{5}$. By similar logic if player $i$ was assigned to their own computer then there is a $1/5$ chance of running into cost $3$, $1/5$ chance of cost $2$ and $3/5$ chance of cost $1$. The expected cost is thus $3/5+2/5+3/5=\frac{8}{5}$. So the overall expected utility of an agent choosing some $a_i'\neq a_{i}$ is $1/2(7/5)+1/2(8/5)=\frac{15}{10}=\frac{3}{2}$. Thus, $s$ is a CE because for any player $i$, choosing an action besides the provided action $a_i$ does not decrease expected cost.

c. The total expected cost is the number of players times the expected cost for each player: $4*\frac{3}{2}=6$.

d. This is not a NE because either of the players who were told to use this one computer are incentivized to play another strategy that isn't guaranteeing they have to share a computer. If they swapped to using a random strategy over the computer not assigned to the other unlucky person they would reduce their cost.

4. (*CE*) A cluster manager decides to allocate the machines as follows. He first chooses either the machines {1, 2, 3} or {4, 5, 6} with equal probability. From this chosen set of three machines, he chooses one machine uniformly at random, and then assigns two players (also chosen uniformly at random) to this machine. The other two players receive the remaining two machines from the initially chosen set of three machines. Show that this is a CCE but not a CE. What is the expected total cost in this CCE?

Choose some arbitrary $i\in [n]$. Using our result in part 3. we know that $\mathbb{E}[c_i(a)]=3/2$. And the expected cost of CCE is 6.

We show $s$ is a CCE. Consider an action $a_i'\in[m]$. There is a 1/2 chance to be assigned to one of {1,2,3} and a 1/2 chance to be assigned to one of {4,5,6}. The expected cost of being assigned to the first set is $1+4/3=\frac{7}{3}$. Being assigned to the second set gives expected cost $1$. So $\mathbb{E}[c_i(a)]<\mathbb{E}[c_i(a_{i}',a_{-i})]$ because $\frac{3}{2}<\frac{5}{3}$. Therefore $s$ is a CCE.

And we show that it is not a CE. If $a_i$ is known and we have a chance to swap then it will be advantageous to do so. Specifically, if $a_i$ is in the first set {1,2,3} we can switch to one of the unused computers and achieve cost $1$ in expectation. Thus this cannot be a CE.