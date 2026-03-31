**Problem 1**
1. Game theory is the study of interactions between self-interested agents. In class, we have seen several stylized games and studied their equilibria. Below are some examples of such games.
(a) Prisoner's dilemma
(b) Stag hunt
(c) Coordination game (a.k.a battle of the sexes)
(d) Rock-paper-scissors
(e) Congestion game (provide an example other than driving)
Pick any two games from the above list. For each game you pick, describe a real-world example where the behavior of agents can be modeled by the game. The real-world example could be from politics, business, technology, or day to day life. In your solution, you should specify the real-world example and describe which action in the game corresponds to which action in the real world. Justify your answer. Please be as clear and concise as possible. See an example below (if you pick the prisoner's dilemma, you will need to come up with a different example).

Example 1:
Stag hunt is similar to two companies who met and both raised the idea of coordinating prices. Each company has the option of choosing to coordinate or choosing to warn the government their competitor is breaking the law. By coordinating both companies can (illegally) attain the highest value. If they both choose to warn the government then neither will move to actually break the law and both companies will continue to get some payout. If one company attempts to fix prices and the other company warns the government then the company that broke the law will face backlash while the tattle-tale company enjoys excess business. The NE are: both tattling while not breaking the law, and both companies breaking the law to set prices. The highest payout is attained when both companies break the law, but the safe strategy is to tattle and not risk being caught red handed. 

Example 2:
Choosing which types of troops to deploy on the ancient battlefield is like Rock-paper-scissors. Say that for a small engagement both sides can choose from spear infantry, archers, and cavalry. Both sides must choose a formation that pairs a unit type of their own against a unit of the opponents. In Rock paper scissors, rock beats scissors, scissors beat paper, and paper beats rock. On the battlefield if spear infantry face cavalry they will win. If cavalry run into archers they may quickly defeat them. And archers can shoot infantry before they close in. If troops pair against troops of the same type the battle is even. In both games there are no pure NE because your opponent always wants to counter your pick. And in this idealized vision of combat both scenarios have the mixed NE (1/3,1/3,1/3).

2. (*Braess' paradox*) Recall Braess' paradox for non-atomic selfish routing. Suppose you obsereved something similar in Madison: the presence of some high speed links in the city's road network has increased average travel times for the drivers.
(a) Say you are in charge of the Wisconsin Department of Transportation. Describe any measures you could introduce to discourage drivers from using these high speed links (without actually closing the roads, which may lead to public backlash).
Improving specific existing roads could decrease the incentive to use the high speed links, alleviating the issue. Another option could be making the high speed link worse - take more time, lower speed limit, tolls, less pleasant in some way, etc.

(b) Say you are in charge of a GPS navigation app (e.g Google maps). Describe any measures you could take to reduce travel times caused due to these links.

One idea would be to stop recommending that path to all users. If enough people used the GPS system this could improve individual travel times. However, the requirement that enough people would be following the GPS may be unrealistic. Furthermore, this is not necessarily a CE or CCE because the strategy suggested by the GPS may be worse from the perspective of each individual than taking the path with the high speed link.

3. (*Perverse incentives*)
British officials in Afghanistan offered poppy farmers $700/acre for destroying their crops. This caused many Afghan farmers to grow as much poppy as possible to collect the reward. Some farmers sold poppy product before destroying their crops reaping extra reward.
Because the British offered more money for growing poppy plants than Afghan farmers could get through growing other crops the British were actually incentivizing Afghan farmers to grow poppy plants.
First, the officials could require proof that the land had been used for poppy farming since before the program was initiated. Although this does decrease the usefulness of the program as a continuing measure. Another measure could be to make the offer one time use only - a farmer must destroy all poppy crops and can only file to claim the reward once. And potentially agree to future audits that no poppy production is occurring. This would encourage farmers to permanently switch to growing other crops.


**Problem 2** CE and CCE in the Coordination Game
Consider the following modified version of the coordination game. Two friends Alice and Bob are planning to attend an event together, Alice wishes to attend a film festival (F) over a ballet (B), whereas Bob wishes to attend the ballet. However, they would also like to spend time with each other. As they cannot communicate with each other, they have to make this decision independently. The utility function for this game is given by the following matrix.

|       |            | Bob        |          |
| ----- | ---------- | ---------- | -------- |
|       | Actions    | Ballet (B) | Film (F) |
| Alice | Ballet (B) | (2, 3)     | (0, 0)   |
|       | Film (F)   | (1, 1)     | (3, 2)   |
1. (*Correlated equilibrium*) Consider the following distribution $s$. Show that it is a CE if $\alpha\leq \frac{3}{5}$.

|       |            | Bob            |                |
| ----- | ---------- | -------------- | -------------- |
|       | Actions    | Ballet (B)     | Film (F)       |
| Alice | Ballet (B) | $(1-\alpha)/2$ | $0$            |
|       | Film (F)   | $\alpha$       | $(1-\alpha)/2$ |
We wish to show that $\mathbb{E}_{a\sim s}[u_{i}(a)|a_{i}]\geq \mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i}) \ | \ a_{i}]$.
Consider first from Alice's perspective. If Alice is told to play B and plays B then she will have expected utility $2((1-\alpha)/2)+0*0=1-\alpha$. And if she didn't follow the recommendation and deviated to following F her expected utility is: $\frac{1-\alpha}{2}*1+0*3=\frac{1-\alpha}{2}$. Equating these values we find for her to be best off following the advice: $1-\alpha\geq \frac{1-a}{2}$. This always holds. Therefore Alice is always better off following the recommendation to play B.
If Alice is told to play F and does play F her expected utility is $\alpha * 1+\frac{1-\alpha}{2}*3=\frac{3-\alpha}{2}$. Deviating to B yields utility $\alpha * 2+\frac{1-\alpha}{2}*0=2\alpha$. Equating these values we find for her to be best off following the the advice: $\frac{3-\alpha}{2}\geq 2\alpha$. So $\alpha\leq \frac{3}{5}$.

Consider now from Bob's perspective. If Bob is told to play B and plays B then he will have expected utility $3((1-\alpha)/2)+\alpha * 1=\frac{3-\alpha}{2}$. And if he didn't follow the recommendation and deviated to following F his expected utility is: $\frac{1-\alpha}{2}*0+\alpha*2=2\alpha$. Equating these values we find for him to be best off following the advice: $\frac{3-\alpha}{2}\geq 2\alpha$. So when $\alpha\leq \frac{3}{5}$.
If Bob is told to play F and does play F his expected utility is $0*0+\frac{1-\alpha}{2}*2=1-\alpha$. Deviating to B yields utility $0*3+\frac{1-\alpha}{2}*1=\frac{1-\alpha}{2}$. Equating these values we find for him to be best off following the the advice: $1-\alpha\geq \frac{1-\alpha}{2}$. This always holds. Therefore Bob is always better off following the recommendation to play F.

The cases where it is not advantageous for anyone to deviate occur when $a\in [0,3/5]$. Therefore this is a CE if $a\leq \frac{3}{5}$.

2. (*Coarse-correlated equilibria*) Consider the distribution given in part 1. Find all values of $\alpha$ for which the distribution is a CCE.
First we find the expected utility of each player following $s$ assuming the other player is following $s$. For Alice:
$\mathbb{E}[u_{A}(s)]=(1-\alpha)+\alpha+\frac{3-3\alpha}{2}=\frac{5-3\alpha}{2}$
For Bob:
$\mathbb{E}[u_{B}(s)]=\frac{3-3\alpha}{2}+(1-\alpha)+\alpha=\frac{5-3\alpha}{2}$
The expected utility for Alice of playing B regardless of $s$ is:
$\mathbb{E}[u_{A}(B)]=\frac{2*(1+\alpha)}{2}+0=1+\alpha$.
The expected utility for Alice of playing F regardless of $s$ is:
$\mathbb{E}[u_{A}(F)]=\frac{1*(1+\alpha)}{2}+\frac{3-3\alpha}{2}=2-\alpha$.
We find that following $s$ is better for Alice when:
$\frac{5-3\alpha}{2}\geq 1+\alpha$ which simplifies to $\alpha\leq \frac{3}{5}$.
And $\frac{5-3\alpha}{2}\geq 2-\alpha$. which simplifies to $\alpha\leq 1$.
So from Alice's perspective for it to be a CCE it must be that $\alpha\leq \frac{3}{5}$.
The expected utility for Bob of playing B regardless of $s$ is:
$\mathbb{E}[u_{B}(B)]=\frac{3-3\alpha}{2}+\frac{1*(1+\alpha)}{2}=2-\alpha$.
The expected utility for Bob of playing F regardless of $s$ is:
$\mathbb{E}[u_{B}(F)]=0+\frac{2*(1+\alpha)}{2}=1+\alpha$.
We find that following $s$ is better for Bob when:
$\frac{5-3\alpha}{2}\geq 2-\alpha$. which simplifies to $\alpha\leq 1$.
And $\frac{5-3\alpha}{2}\geq 1+\alpha$ which simplifies to $\alpha\leq \frac{3}{5}$.
So from Bob's perspective for it to be a CCE it must be that $\alpha\leq \frac{3}{5}$.
Therefore the values for $\alpha$ to make a CCE are $\alpha\in [0,\frac{3}{5}]$.


**Problem 3** Solving two player games via linear programs
In this question you will derive and implement LP to compute safe strategies, CE, and CCE in two player games. In this problem, we will assume that player $1$ has $m$ actions and player $2$ has $n$ actions. We will let $u_i(j,k)$  denote the utility of player $i\in\{1,2\}$ when player $1$ chooses action $j\in\mathcal{A}_1=[m]$ and player $2$ chooses $k\in\mathcal{A}_2=[n]$.
1. (*Safe strategies*) Write two LPs to compute the (*i*) safe strategy of player $1$ and (*ii*) safe strategy of player $2$ in a two player game.
A safe strategy is a strategy $s_i\in \Delta(\mathcal{A_{i}})$ such that $\min_{s_{-i}}u_i(s_i,s_{-i})\geq \min_{s_{-i}^*} u_i(s_i^*,s_{-i}^*) \ \forall s_{i}^*$. When trying to find the safe strategy we can make the simplification of comparing against all the opponents actions. This is equivalent because the strategy that minimizes the expected utility in the worst case for player 1 is a pure action for player 2. We can rewrite the utility of player $1$ as:
$$
\begin{align*}
&u_1(s_1,s_2) \\
=&\mathbb{E}_{a\sim s}[u_{1}(a_{1},a_{2})] \\
=&\sum_{i\in[m]}\sum_{j\in[n]}(u_{1}(i,j))(x_{i}y_{j})
\end{align*}
$$
Where $x_i$ is the probability of player 1 choosing action $i$, and $y_j$ is the probability of player 2 choosing action $j$. Naturally $\sum_{i\in [m]}x_{i}=1,x_{i}\geq 0$ and $\sum_{j\in [n]}y_{j}=1,y_{i}\geq 0$. 
We construct the LP:
$$
\begin{align*}
\max \ &z \\
\text{s.t \ } z\leq \sum_{j\in [m]}&(x_{j})(u_{1}(j,k)) \ \forall k\in [n]\\
\sum_{i\in [m]} &x_{i}=1 \\
z,x_{1},&\dots,x_{m}\geq 0
\end{align*}
$$
The safe strategy for player 2 can be computed using the LP:
$$
\begin{align*}
\max \ z \\
\text{s.t \ } z\leq &\sum_{j\in [n]}(y_{j})(u_{2}(k,j)) \ \forall k\in [m]\\
&\sum_{i\in [n]} y_{i}=1 \\
&z,y_{1},\dots,y_{n}\geq 0
\end{align*}
$$
2. (*Maximizing social welfare*) The social welfare $W^{\text{SOC}}(s)$ of a joint distribution $s\in\Delta([m]\times [n])$ is the expected sum of agent utilities, i.e., $W^{\text{SOC}}(s)=\mathbb{E}_{a\sim s}[u_1(a_1,a_2)+u_2(a_1,a_2)]$. Write two LPs to compute $(i)$ the CE which maximizes the social welfare, and $(ii)$ the CCE which maximizes the social welfare.
First let us lay out an LP to compute the maximum social welfare using a joint distribution $s$.
$$
\begin{align*}
\max \ &\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}(u_{1}(i,j)+u_{2}(i,j)) \\
\text{s.t.} \ &\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$
Now we wish to enforce the additional constraint that this is a CE. Namely for all players $i$ and for all actions $a_i,a_i'\in\mathcal{A}_i$
$$
\mathbb{E}_{a\sim s}[u_{i}(a_{i},a_{-i})|a_{i}]\geq\mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})|a_{i}]
$$
Fundamentally, we want to check that for every pair of actions it is best to follow $a\sim s$. For player 1 and player 2 respectively we have:
$$
\begin{align*}
\sum_{j\in [n]}s_{ij}u_{1}(i,j)\geq \sum_{j\in [n]}s_{ij}u_{1}(i',j) \ \forall i,i'\in[m] \\
\sum_{i\in [m]}s_{ij}u_{2}(i,j)\geq \sum_{i\in [m]}s_{ij}u_{2}(i,j') \ \forall j,j'\in[n]
\end{align*}
$$
The full LP to find a CE is:
$$
\begin{align*}
\max \ & \sum_{i\in[m]}\sum_{j\in[n]}s_{ij}(u_{1}(i,j)+u_{2}(i,j)) \\
\text{s.t.} \ &\sum_{j\in [n]}s_{ij}u_{1}(i,j)\geq \sum_{j\in [n]}s_{ij}u_{1}(i',j) \ \forall i,i'\in[m] \\
&\sum_{i\in [m]}s_{ij}u_{2}(i,j)\geq \sum_{i\in [m]}s_{ij}u_{2}(i,j') \ \forall j,j'\in[n] \\
&\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$
Next we are interested in an LP for finding CCE. In a CCE it is best (over any other strategy) for each player to follow the suggested action without prior knowledge of which action is selected. We can modify the last LP to find the CCE that maximizes welfare:
$$
\begin{align*}
\max \ &\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}(u_{1}(i,j)+u_{2}(i,j)) \\
\text{s.t.} \ &\sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{1}(i,j)\geq \sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{1}(i',j) \ \forall i'\in [m]\\
&\sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{2}(i,j)\geq \sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{2}(i,j') \ \forall j'\in [n]\\
&\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$

3. (*Maximizing egalitarian welfare*) The egalitarian welfare $W^{\text{egal}}(s)$ of a joint distribution $s\in\Delta(\mathcal{A}_{1}\times\mathcal{A}_{2})$ is the minimum expected utility of either agent, i.e., $W^{\text{egal}}(s)=\min_{i\in\{1,2\}}\mathbb{E}_{a\sim s}[u_i(a_1,a_2)]$. Write three LPs to compute ($i$) the joint distribution $s$ which maximizes the egalitarian welfare, ($ii$) the CE which maximizes the egalitarian welfare, and ($iii$) the CCE which maximizes the egalitarian welfare.
Before we were maximizing the sum of the two agents expected utilities. Now we are maximizing the minimum of the two agents expected utilities. Before our optimization function was:
$$
\max\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}(u_{1}(i,j)+u_{2}(i,j))
$$
And now we have:
$$
\max\min[\sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{1}(i,j)),\sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{2}(i,j))]
$$
This objective function is non-linear, so we need to use an auxiliary variable to fix this. For ($i$) computing $s$ to maximize egalitarian welfare we have the LP:
$$
\begin{align*}
\max \ &v \\
\text{s.t.} \ &v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{1}(i,j)) \\
&v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{2}(i,j)) \\
&\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$
For ($ii$) computing a CE that maximizes egalitarian welfare we have the LP:
$$
\begin{align*}
\max \ & v \\
\text{s.t.} \ &v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{1}(i,j)) \\
&v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{2}(i,j)) \\
&\sum_{j\in [n]}s_{ij}u_{1}(i,j)\geq \sum_{j\in [n]}s_{ij}u_{1}(i',j) \ \forall i,i'\in[m] \\
&\sum_{i\in [m]}s_{ij}u_{2}(i,j)\geq \sum_{i\in [m]}s_{ij}u_{2}(i,j') \ \forall j,j'\in[n] \\
&\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$
And for ($iii$) computing a CCE that maximizes egalitarian welfare we have the LP:
$$
\begin{align*}
\max \ & v \\
\text{s.t.} \ &v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{1}(i,j)) \\
&v\leq \sum_{i\in[m]}\sum_{j\in[n]}(s_{ij})(u_{2}(i,j)) \\
&\sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{1}(i,j)\geq \sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{1}(i',j) \ \forall i'\in [m]\\
&\sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{2}(i,j)\geq \sum_{i\in [m]}\sum_{j\in [n]}s_{ij}u_{2}(i,j') \ \forall j'\in [n]\\
&\sum_{i\in[m]}\sum_{j\in[n]}s_{ij}=1 \\
&s_{ij}\geq 0 \ \forall i\forall j
\end{align*}
$$

4. (*Implementation*) See the given Python starter code given with this homework. Implement the following functions in the file $\texttt{solve\_via\_lps.py}$. In all cases, the arguments to the function are two $m\times n$ matrices $\texttt{Q1,Q2}$, which represent player utilities, where the $(i,j)^{\text{th}}$ element of $\texttt{Q1}$ and $\texttt{Q2}$ denote $u_{1}(i,j)$ and $u_2(i,j)$ respectively.
(a) $\texttt{compute\_two\_player\_safe\_strategies\_via\_lp}$. Using your solution to part 1, write two LPs to compute the safe strategies of both players. Return both safe strategies.
(b) $\texttt{compute\_optimal\_social\_welfare}$. Return the optimal social welfare, given the utility matrices.
We need not use LP. Simply search for the entry with the highest social welfare
(c) $\texttt{compute\_optimal\_egal\_welfare}$. Using your solution to part 3, write an LP to compute the optimal egalitarian welfare.
(d) $\texttt{compute\_two\_player\_social\_welfare\_maximzing\_ce\_via\_lp}$. Using your solution to part 2, write an LP to compute the CE with the maximum social welfare. Return both the optimal welfare value and the optimal CE.

(e) $\texttt{compute\_two\_player\_social\_welfare\_maximzing\_cce\_via\_lp}$. Using your solution to part 2, write an LP to compute the CE with the maximum social welfare. Return both the optimal welfare value and the optimal CCE.

(f) $\texttt{compute\_two\_player\_egal\_welfare\_maximzing\_ce\_via\_lp}$. Using your solution to part 3, write an LP to compute the CE with the maximum egalitarian welfare. Return both the optimal welfare value and the optimal CE.

(g) $\texttt{compute\_two\_player\_egal\_welfare\_maximzing\_cce\_via\_lp}$. Using your solution to part 3, write an LP to compute the CCE with the maximum egalitarian welfare. Return both the optimal welfare value and the optimal CCE.

```
Game 1: random_game_4_5 (m=4, n=5)
  * Computing safe strategies
      - Player 1 safe strategis: [0.        0.        0.4056338 0.5943662]
      - Player 2 safe strategis: [0.         0.06732673 0.         0.93267327 0.        ]
  * Computing optimal social and egalitarian welfare
      - Optimal social welfare : 1.666
      - Optimal egalitarian welfare : 0.7707699680511182
  * Computing a correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CE: 1.637335416308038
      - PoS_CE_SW = 1.0175068488755936
      - CE: [ [0.13967252379903478, 0.0, ...],  [0.0, 0.0, ...],  ...]
  * Computing a coarse correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CCE: 1.657128801431127
      - PoS_CCE_SW = 1.0053533548878106
      - CCE: [ [0.0, 0.0, ...],  [0.0, 0.0, ...]  ...]
  * Computing a correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CE: 0.7165222739281245
      - PoS_CE_EW: 1.07570971077507
      - CE: [ [0.022942752952606598, 0.09009420879998868, ...],  [0.0, -0.0, ...]  ...]
  * Computing a coarse correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CCE: 0.7608240275362743
      - PoS_CCE_EW: 1.0130725899220758
      - CCE: [ [0.0, 0.0, ...],  [0.0, 0.1079924938202607, ...]  ...]

Game 2: coordination_game (m=2, n=2)
  * Computing safe strategies
      - Player 1 safe strategis: [0.41176471 0.58823529]
      - Player 2 safe strategis: [0.58823529 0.41176471]
  * Computing optimal social and egalitarian welfare
      - Optimal social welfare : 17
      - Optimal egalitarian welfare : 8.5
  * Computing a correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CE: 17.0
      - PoS_CE_SW = 1.0
      - CE: [ [1.0, 0.0, ...],  [0.0, 0.0, ...],  ...]
  * Computing a coarse correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CCE: 17.0
      - PoS_CCE_SW = 1.0
      - CCE: [ [1.0, 0.0, ...],  [0.0, 0.0, ...]  ...]
  * Computing a correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CE: 8.5
      - PoS_CE_EW: 1.0
      - CE: [ [0.5, 0.0, ...],  [0.0, 0.5, ...]  ...]
  * Computing a coarse correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CCE: 8.5
      - PoS_CCE_EW: 1.0
      - CCE: [ [0.5, 0.0, ...],  [0.0, 0.5, ...]  ...]

Game 3: synthetic_2_2 (m=2, n=2)
  * Computing safe strategies
      - Player 1 safe strategis: [0.71428571 0.28571429]
      - Player 2 safe strategis: [0.4 0.6]
  * Computing optimal social and egalitarian welfare
      - Optimal social welfare : 12
      - Optimal egalitarian welfare : 5.666666666666667
  * Computing a correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CE: 8.314285714285713
      - PoS_CE_SW = 1.4432989690721651
      - CE: [ [0.02857142857142857, 0.17142857142857143, ...],  [0.1142857142857143, 0.6857142857142857, ...],  ...]
  * Computing a coarse correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CCE: 8.314285714285713
      - PoS_CCE_SW = 1.4432989690721651
      - CCE: [ [0.02857142857142857, 0.17142857142857143, ...],  [0.1142857142857143, 0.6857142857142857, ...]  ...]
  * Computing a correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CE: 2.7142857142857144
      - PoS_CE_EW: 2.087719298245614
      - CE: [ [0.02857142857142857, 0.17142857142857143, ...],  [0.1142857142857143, 0.6857142857142857, ...]  ...]
  * Computing a coarse correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CCE: 2.7142857142857144
      - PoS_CCE_EW: 2.087719298245614
      - CCE: [ [0.02857142857142857, 0.17142857142857143, ...],  [0.1142857142857143, 0.6857142857142857, ...]  ...]

Game 4: random_game_12_10 (m=12, n=10)
  * Computing safe strategies
      - Player 1 safe strategis: [0.         0.         0.31193645 0.         0.04862775 0.
 0.         0.         0.         0.39670958 0.24272623 0.        ]
      - Player 2 safe strategis: [0.041148   0.1400297  0.08045873 0.         0.00355741 0.
 0.20364345 0.28581588 0.13764046 0.10770638]
  * Computing optimal social and egalitarian welfare
      - Optimal social welfare : 1.908
      - Optimal egalitarian welfare : 0.9424000000000001
  * Computing a correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CE: 1.8668343568013415
      - PoS_CE_SW = 1.0220510422087967
      - CE: [ [0.0, 0.0, ...],  [0.0, 0.0, ...],  ...]
  * Computing a coarse correlated equilibrium to maximize social welfare
      - Optimal social welfare at a CCE: 1.9032927536231874
      - PoS_CCE_SW = 1.0024732119469544
      - CCE: [ [0.0, 0.0, ...],  [0.0, 0.0, ...]  ...]
  * Computing a correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CE: 0.920535629846525
      - PoS_CE_EW: 1.0237517912882095
      - CE: [ [0.0, 0.0, ...],  [0.0, 0.0, ...]  ...]
  * Computing a coarse correlated equilibrium to maximize egalitarian welfare
      - Optimal egal welfare at a CCE: 0.9424000000000009
      - PoS_CCE_EW: 0.9999999999999992
      - CCE: [ [0.0, 0.0, ...],  [0.0, 0.0, ...]  ...]
```


5. (*Price of stability*) Let us define the price of stability for the social welfare with respect to CE and CCE as follows:
$$
\text{PoS}_{\text{CE}}^{\text{SOC}}= \frac{\max_{s}W^{\text{SOC}}(s)}{\max_{s\text{ is a CE}}W^{\text{SOC}}(s)}, \ \ \ \text{PoS}_{\text{CCE}}^{\text{SOC}}=\frac{\max_{s}W^{\text{SOC}}(s)}{\max_{s\text{ is a CCE}}W^{\text{SOC}}(s)}
$$
Above $s$ refers to any *joint distribution* in $\Delta([m]\times[n])$. We can similarly define the price of stability for the egalitarian welfare with respect to CE and CCE as follows:
$$
\text{PoS}_{\text{CE}}^{\text{egal}}= \frac{\max_{s}W^{\text{egal}}(s)}{\max_{s\text{ is a CE}}W^{\text{egal}}(s)}, \ \ \ \text{PoS}_{\text{CCE}}^{\text{egal}}=\frac{\max_{s}W^{\text{egal}}(s)}{\max_{s\text{ is a CCE}}W^{\text{egal}}(s)}
$$
(a) Briefly, explain why the following inequalities must be true.
$$
\text{PoS}_{\text{CE}}^{\text{SOC}}\geq\text{PoS}_{\text{CCE}}^{\text{SOC}}, \ \ \ \text{PoS}_{\text{CE}}^{\text{egal}}\geq \text{PoS}_{\text{CCE}}^{\text{egal}}
$$
Using algebra these statements simplify to $\max_{s\text{ is a CCE}}W^{\text{SOC}}(s)\geq \max_{s\text{ is a CE}}W^{\text{SOC}}(s)$ and $\max_{s\text{ is a CCE}}W^{\text{egal}}(s)\geq \max_{s\text{ is a CE}}W^{\text{egal}}(s)$. In words this is that the CCE maximizing social welfare achieves at least as good a value as the best CE. And the same for egalitarian welfare. This is obviously true because Every CE is also a CCE, but not every CCE is a CE. There cannot be a CE $s$ with higher social welfare than all CCE because $s$ is also a CCE.

(b) Are the values you obtained in the games above consistent with this observation. See the outputs generated for the $\texttt{PoS\_XX\_YY}$ quantities in the starter code.
Yes my values are consistent!


**Problem 4** Deterministic policies in the experts problem
Recall the setting for the experts problem. There are a set of $K$ actions. On round $t$, a *learner* chooses a probability distribution $p_t=(p_1(1),\dots,p_t(K))\in \Delta_{K}$. An action $A_t$ is sampled from $p_t$. The environment simultaneously (without knowledge of $A_t$) chooses a loss vector $\ell_t=(\ell_t(1),\dots,\ell_t(K))\in[0,1]^K$, where $\ell_t(i)$ is the loss for action $i$. The leaner observes the entire loss vector $\ell_t$, i.e. the losses for *all* actions. The learner's expected loss on round $t$ is $\mathbb{E}[\ell_t(A_t)]=\sum_{i=1}^Kp_t(i)\ell_t(i)=p_t^\top \ell_t$.
A learner's policy $\pi$ maps the previous losses to a distribution for round $t$, i.e., $p_t=\pi(\{\ell_s\}_{s=1}^{t-1})$. The regret $R_T(\pi,\ell)$ of a policy $\pi$ for a given sequence of losses $\ell=\{\ell_1,\dots,\ell_T\}$ is the difference between her cumulative expected loss and the best fixed action in hindsight:
$$
R_{T}(\pi,\ell)=\sum_{t=1}^Tp_{t}^\top \ell_{t}-\min_{i\in[K]}\sum_{t=1}^T\ell_{t}(i)=\sum_{t=1}^Tp_{t}^\top \ell_{t}-\min_{p\in \Delta K}\sum_{t=1}^Tp^\top \ell_{t}
$$
$\textbf{Deterministic policy}$. We say that a policy is deterministic if, on each round, it chooses $p_t$ to be a unit vector $e_{A_t}$ for some $A_t\in[K]$. That is, the action $A_t$ is a function of the losses $\{\ell_s\}_{s=1}^{t-1}$ in the previous $t-1$ rounds.
Show that any deterministic policy will have linear regret. That is, for any deterministic policy $\pi$ and any $T$, there exists a loss sequence $\ell=\{\ell_{1},\dots,\ell_{T}\}$ such that $R_T(\pi,\ell)\in \Omega(T)$.

Let $\pi$ be a deterministic policy. Because $\pi$ is deterministic, the action $A_t$ chosen at round $t$ is entirely determined by the sequence of previous losses $\{\ell_1, \dots, \ell_{t-1}\}$. Therefore, an adversary can perfectly predict the learner's action $A_t$ before choosing the loss vector $\ell_t$ for that round. Suppose the adversary constructs a loss sequence such that at each round $t$, the learner's chosen action suffers the maximum possible loss, while all other actions suffer zero loss. That is: $\ell_t(i) = \begin{cases} 1 & \text{if } i = A_t \\ 0 & \text{if } i \neq A_t \end{cases}$.
Since the learner plays $A_t$, the learner's expected loss at round $t$ is exactly: $p_t^\top \ell_t = \ell_t(A_t) = 1$ Summing this over $T$ rounds, the cumulative loss of the learner is exactly $T$: $\sum_{t=1}^T p_t^\top \ell_t = \sum_{t=1}^T 1 = T$.
Next, consider the best fixed action in hindsight. At each round, exactly one action receives a loss of 1 and the rest receive 0, so the sum of losses across all experts at round $t$ is 1.
$\sum_{i=1}^K \sum_{t=1}^T \ell_t(i) = \sum_{t=1}^T \sum_{i=1}^K \ell_t(i) = \sum_{t=1}^T 1 = T$
Since the total cumulative loss distributed among all $K$ actions is exactly $T$, the pigeonhole principle guarantees that there must exist at least one action $i^*$ whose cumulative loss is at most the average: $\sum_{t=1}^T \ell_t(i^*) \leq \frac{T}{K}$. Now we can compute a lower bound for the regret:
$$
\begin{align*} R_T(\pi,\ell) &= \sum_{t=1}^T p_t^\top \ell_t - \min_{i\in[K]}\sum_{t=1}^T \ell_t(i) \\ &\geq T - \frac{T}{K} \\ &= T\left(1 - \frac{1}{K}\right)
\end{align*}
$$
Assuming $K \geq 2$ the term $\left(1 - \frac{1}{K}\right)$ is a strictly positive constant bounded below by $\frac{1}{2}$. Therefore, the regret grows linearly with $T$, and we conclude that: $R_T(\pi,\ell) \in \Omega(T)$.


**Problem 5** Other policies for the experts problem
In class, we studied the Hedge algorithm for the experts problem and showed that its regret could be bounded by $R_T\leq 2\sqrt{T\log(K)}$. In this question we will study other policies for the experts problem.
1. (*Polynomial weights*) Our first policy, shown below, takes a learning rate parameter $\eta\in(0,1/2)$ as input. We initialize a weight vector to $\textbf{1}_K$. On each round, we set $p_t$ so that the probability of selecting action $i$ is proportional to $w_t(i)$, i.e. $p_t(i) \propto w_{t}(i)$. At the end of the round, we update the weights as follows: $w_t(i)\leftarrow w_{t-1}(i)(1-\eta \ell_{t}(i))$. Observe that if we replace the update with $w_t(i)\leftarrow w_{t-1}(i)e^{-\eta \ell_{t}(i)}$ instead, we obtain the Hedge algorithm.


We will bound the regret of this policy $\pi^{\text{PW}}$.
(a) Let $\ell=\{\ell_{1},\dots,\ell_{T}\}$ be a sequence of losses. Let $\Phi_{t}=\frac{1}{\eta}\log(\sum_{j=1}^Kw_{t}(j))$. First show that $\Phi_{t}-\Phi_{t-1}\leq -p_{t}^\top \ell_{t}$. Hint: You may use the inequality $\log(1-x)\leq -x$ for all $x<1$.

Let $W_t$ be the sum of the weights of the experts at the end of round $t$. Then $p_t(i)=\frac{w_{t-1}(i)}{W_{t-1}}$. We can rewrite the difference of $\Phi_t-\Phi_{t-1}$.
$$
\Phi_t-\Phi_{t-1}=\frac{1}{\eta}\log(W_{t})-\frac{1}{\eta}\log(W_{t-1})=\frac{1}{\eta}\log\left( \frac{W_{t}}{W_{t-1}} \right)
$$
Summing over experts 1 through $K$ we can use the formula for weight updates to see:
$$
W_{t}=\sum_{i=1}^{K}w_{t-1}(i)(1-\eta \ell_{t} (i))=W_{t-1}-\eta \sum_{i=1}^Kw_{t-1}(i)\ell_{t}(i)
$$
Dividing both sides by $W_{t-1}$ yields:
$$
\begin{align*}
&\frac{W_{t}}{W_{t-1}}=1-\eta \sum_{i=1}^K \frac{w_{t-1}(i)\ell_{t}(i)}{W_{t-1}} \\
&=1-\eta \sum_{i=1}^K p_{t}(i)\ell_{t}(i) \text{ apply definition of $p_t$} \\
&=1-\eta(p_{t}^\top \ell_{t}) \\
&\Phi_{t}-\Phi_{t-1}=\frac{1}{\eta}\log(1-\eta(p_{t}^\top \ell_{t}) \text{ recall the equation} \\
&\Phi_{t}-\Phi_{t-1}\leq \frac{1}{\eta}(-\eta(p_{t}^\top \ell_{t})) \text{ substitute and use the hint} \\
&\Phi_{t}-\Phi_{t-1}\leq -p_{t}^\top \ell_{t}
\end{align*}
$$
Thus we have shown the desired inequality.

(b) Using the result from part 1a, show that $R_{T}(\pi^{\text{PW}},\ell)\leq \frac{1}{\eta}\log(K)+\eta T$. Hint: You may use the inequality $\log(1-x)\geq -x-x^2$ for $x\in(0,1/2)$.

From part (a), we know that $\Phi_t-\Phi_{t-1}\leq -p_t^\top \ell_t$. Summing this inequality from $t=1$ to $T$ produces:
$\sum_{t=1}^T (\Phi_t-\Phi_{t-1}) = \Phi_T-\Phi_0 \leq -\sum_{t=1}^T p_t^\top \ell_t$

Rearranging this inequality gives us an upper bound on the cumulative expected loss:
$\sum_{t=1}^T p_t^\top \ell_t \leq \Phi_0-\Phi_T$

At $t=0$, the weights are initialized to $\textbf{1}_K$, so the sum of the initial weights is $W_0=K$. Therefore, the initial potential is:
$\Phi_0=\frac{1}{\eta}\log(K)$

To find a lower bound for $\Phi_T$, let $i^*$ be the best-performing expert in hindsight. The sum of the final weights $W_T$ must be at least the weight of this single expert, $w_T(i^*)$. We can rewrite the lower bound for $\Phi_T$ using the weight update formula and the given hint:
$$
\begin{align*}
&\Phi_T \\
&\geq\frac{1}{\eta}\log(w_T(i^*)) \text{ since $W_T \geq w_T(i^*)$} \\
&=\frac{1}{\eta}\log\left(\prod_{t=1}^T (1-\eta \ell_t(i^*))\right) \text{ apply formula for weight updates} \\
&=\frac{1}{\eta}\sum_{t=1}^T \log(1-\eta \ell_t(i^*)) \text{ apply properties of logs} \\
&\geq\frac{1}{\eta}\sum_{t=1}^T (-\eta \ell_t(i^*) - (\eta \ell_t(i^*))^2) \text{ substitute and use the hint} \\
&\geq\frac{1}{\eta}\sum_{t=1}^T (-\eta \ell_t(i^*) - \eta^2) \text{ since losses are bounded $\ell_t(i^*) \in [0,1]$} \\
&=-\sum_{t=1}^T \ell_t(i^*) - \eta T
\end{align*}
$$
Finally, we substitute $\Phi_0$ and our lower bound for $\Phi_T$ back into the inequality:
$$
\begin{align*}
&\sum_{t=1}^T p_t^\top \ell_t \leq \frac{1}{\eta}\log(K) - \left(-\sum_{t=1}^T \ell_t(i^*) - \eta T\right) \\
&\sum_{t=1}^T p_t^\top \ell_t - \sum_{t=1}^T \ell_t(i^*) \leq \frac{1}{\eta}\log(K) + \eta T \\
&R_T(\pi^{\text{PW}}, \ell) \leq \frac{1}{\eta}\log(K) + \eta T
\end{align*}
$$
Thus we have shown the desired inequality.

2. (*Gradient descent*) We will now present a policy based on gradient descent. We will first introduce some notation. For vectors $x,y\in \mathbb{R}^n$, let $x^\top y=\sum_{i=1}^n x_{i}y_{i}$ denote the inner product, let $||x||_{2}$ denote the $\ell_{2}$ distance of $x$ where $||x||_{2}^2=x^\top x$. Consider the following policy $\pi^{\text{GD}}$. First, choose some arbitrary $p_1\in\Delta_n$ for round 1. Then, iteratively update it based on the observed losses as follows:
$$
w_{t+1}\leftarrow p_{t}-\eta \ell_{t}, \ \ \ \ \ p_{t+1} \leftarrow \text{proj}_{\Delta_{K}}(w_{t+1})
$$
(a) (*Bound on the instantaneous regret*) Consider any $p\in \Delta_{n}$. Show that on round $t$,
$$
\ell_{t}^\top (p_{t}-p)\leq \frac{1}{2\eta}(||p-p_{t})||_{2}^2-||p-p_{t+1}||_{2}^2)+\frac{\eta K}{2}
$$
Hint: You may start by trying to upper bound $||p-p_{t+1}||_{2}^2$. The following facts may be useful:
* For any $p\in \Delta_{K},w\in \mathbb{R}^{K}$, and $S\subset \mathbb{R}^K$, we have $||p-\text{proj}_{S}(w)||_{2}^2\leq ||p-w||_{2}^2$
* As $\ell_{t} \in [0,1]^K$, we have $||\ell_{t}||_{2}^2\leq K$ for all rounds $t$.
* For any $a,b\in \mathbb{R}^n$, we have $||a+b||_{2}^2=||a||_{2}^2+||b||_{2}^2+2a^\top b$.
* For any $a\in \mathbb{R}^n$ and $c\in \mathbb{R}$, we have $||ca||_2^2=c^2||a||_{2}^2$.

We want to upper bound the distance between the optimal distribution $p$ and our next updated distribution $p_{t+1}$. Using the provided hints:
$$
\begin{align*}
||p-p_{t+1}||_{2}^2 &= ||p-\text{proj}_{\Delta_K}(w_{t+1})||_{2}^2 \\
&\leq ||p-w_{t+1}||_{2}^2 \text{ using the projection property since } p \in \Delta_K \\
&= ||p-(p_t-\eta \ell_t)||_{2}^2 \\
&= ||(p-p_t)+\eta \ell_t||_{2}^2 \\
&= ||p-p_t||_{2}^2 + ||\eta \ell_t||_{2}^2 + 2(p-p_t)^\top(\eta \ell_t) \text{ expand using } ||a+b||_2^2 \text{ hint} \\
&= ||p-p_t||_{2}^2 + \eta^2||\ell_t||_{2}^2 + 2\eta(p-p_t)^\top \ell_t \\
&\leq ||p-p_t||_{2}^2 + \eta^2 K - 2\eta\ell_t^\top(p_t-p) \text{ use } ||\ell_t||_2^2 \leq K \text{ and rearrange inner product}
\end{align*}
$$
Next isolate the instantaneous regret term $\ell_t^\top(p_t-p)$:
$$
\begin{align*}
2\eta\ell_t^\top(p_t-p) &\leq ||p-p_t||_{2}^2 - ||p-p_{t+1}||_{2}^2 + \eta^2 K \\ \ell_t^\top(p_t-p) &\leq \frac{1}{2\eta}(||p-p_t||_{2}^2 - ||p-p_{t+1}||_{2}^2) + \frac{\eta K}{2}
\end{align*}
$$
Thus we have shown the desired inequality for the instantaneous regret.

(b) (*Bound on the cumulative regret*) Using the result in part 2a, show that, for an appropriate choice of $\eta$, we have $R_T(\pi^\text{GD},\ell)\in\mathcal{O}(\sqrt{KT})$ for any loss sequence $l$. Hint: Recall, from (1) there are two equivalent ways to define the regret. To apply the result in part 2a, choose an appropriate $p\in\Delta_{K}$ and relate it to the regret incurred by the policy on round $t$.

The cumulative regret of the policy against any fixed distribution $p \in \Delta_K$ is the sum of the instantaneous regrets over $T$ rounds. We can sum the inequality from part (a) from $t=1$ to $T$:
$$
\begin{align*}
R_T(\pi^{\text{GD}}, \ell) &= \max_{p \in \Delta_K} \sum_{t=1}^T \ell_t^\top(p_t-p) \\
&\leq \max_{p \in \Delta_K} \sum_{t=1}^T \left[ \frac{1}{2\eta}(||p-p_t||_{2}^2 - ||p-p_{t+1}||_{2}^2) + \frac{\eta K}{2} \right]
\end{align*}
$$
The sum of the distance differences is:
$$
\begin{align*}
\sum_{t=1}^T \ell_t^\top(p_t-p) &\leq \frac{1}{2\eta}(||p-p_1||_{2}^2 - ||p-p_{T+1}||_{2}^2) + \frac{T\eta K}{2} \\ &\leq \frac{1}{2\eta}||p-p_1||_{2}^2 + \frac{T\eta K}{2} \text{ since } -||p-p_{T+1}||_{2}^2 \leq 0
\end{align*}
$$
To bound $||p-p_1||_{2}^2$, note that both $p$ and $p_1$ are probability distributions in the simplex $\Delta_K$. The maximum squared Euclidean distance between any two points in the probability simplex is exactly 2. Therefore, $||p-p_1||_{2}^2 \leq 2$. Substituting this in:
$$
\begin{align*}
R_T(\pi^{\text{GD}}, \ell) &\leq \frac{2}{2\eta} + \frac{T\eta K}{2} = \frac{1}{\eta} + \frac{T\eta K}{2} 
\end{align*}
$$
To find the optimal learning rate $\eta$, we minimize this bound by taking the derivative with respect to $\eta$ and setting it to 0:
$$
\begin{align*}
-\frac{1}{\eta^2} + \frac{TK}{2} &= 0 \implies \eta = \sqrt{\frac{2}{TK}} \end{align*}
$$

Substituting our optimal $\eta$ back into the regret bound yields:
$$
\begin{align*} R_T(\pi^{\text{GD}}, \ell) &\leq \frac{1}{\sqrt{\frac{2}{TK}}} + \frac{TK}{2} \left(\sqrt{\frac{2}{TK}}\right) \\
&= \sqrt{\frac{TK}{2}} + \sqrt{\frac{TK}{2}} \\
&= \sqrt{2KT}
\end{align*}
$$
Thus $R_T(\pi^{\text{GD}}, \ell) \in \mathcal{O}(\sqrt{KT})$.