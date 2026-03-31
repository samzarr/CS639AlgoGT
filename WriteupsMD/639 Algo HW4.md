Describe a real-world system where the goals of the participants are misalign with that of a social planner, leading to strategic/manipulative behavior from the participants, and consequently socially less desirable outcomes. Suggest at least one alternative design which will completely or partially address these considerations. Your solution should:
1. Describe the problem.
2. Intuitively describe the reasons for strategic behavior along with empirical or anecdotal evidence that participants are doing so.
3. Describe how it leads to less desirable social outcomes.
4. Explain how your solution will mitigate or completely eliminate strategic considerations.
1\. Problem: Companies may purposely add allergens to their products so they can label the food as containing them instead of working to ensure there is no cross-contamination.
2\. If a food contains even small amounts of an allergen that is not properly labeled that is a major legal risk for corporations. For food companies it can be expensive and difficult to ensure there is absolutely no sesame in certain food products if other products the company produces do use sesame. It is much easier and cheaper to add a small amount of sesame flour to all products and list sesame as an allergen, abiding by guidelines. 
3\. Regulations intended to make it easier for patients instead make the environment far more hostile. Food that before one wouldn't expect to contain sesame now might contain sesame, restricting the number of foods patients can eat and making it harder to live life without being reliant on food labels. Companies too are wasting effort of unnecessary ingredients and labels.
4\. Alternative solution 1: levels of safety. Instead of broadly requiring all allergens must be listed in ingredients, companies are given the option to declare risk of contamination. This could be divided into levels, where for example level 1 represents trivial cross contamination risk where sesame is used on fully different equipment. And level 2 represents non-trivial cross contamination risk where the same equipment is used for sesame and non-sesame products. In this scenario companies are incentivized to truthfully report the risk of sesame cross contamination without fear of legal ramifications.
Alternative solution 2: Directly 'patch' the issue by making it illegal to purposely add allergens. This is potentially effective if enforced properly, but it is hard to enforce and punishes businesses.

**Problem 2** No-swap-regret dynamics converges to a CE
In an $n$ player game, let player $i$'s action space be $\mathcal{A}_{i}$. Denote $\mathcal{A}=\bigtimes_{i=1}^n\mathcal{A}_{i}$ and $\mathcal{A}_{-i}=\bigtimes_{j\neq i}A_{j}$. Let $u_{i}:\mathcal{A}\rightarrow[-\frac{1}{2},\frac{1}{2}]$ be the (bounded) utility function of player $i$, where $u_i(a)$ is her utility under action profile $a\in \mathcal{A}$.
In this question, we will show that no-swap-regret dynamics converge to a CE. To do so, we will first introduce a specific definition for an approximation of a CE (one can define other ways to approximate CEs, but this one is useful for no-swap-regret dynamics). to motivate this notion of approximation, we will first develop an equivalent definition of a CE. Recall that a joint distribution $s\in\Delta(\mathcal{A})$ is a CE if, for all players $i$, we have
$$
\mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})|a_{i}=a_{i}']\geq \mathbb{E}_{a\sim s}[u_{i}(a_{i}'',a_{-i})|a_{i}=a_{i}'], \ \text{for all } a_{i}',a_{i}'',\in \mathcal{A}_{i}.
$$
1. (*Equivalent definition of a CE*) A function $\sigma_{i}:\mathcal{A}_{i}\rightarrow \mathcal{A}_{i}$ which maps each action of player $i$ to another action is called a *swap function* for player $i$. Show that $s$ is a CE if and only if for all players $i$, we have
$$
\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})], \ \text{for all swap functions } \sigma_{i}.
$$
First we prove $1\implies 2$. Assume that $s$ is CE. Then we know
$$
\mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})|a_{i}=a_{i}']\geq \mathbb{E}_{a\sim s}[u_{i}(a_{i}'',a_{-i})|a_{i}=a_{i}'], \ \text{for all } a_{i}',a_{i}'',\in \mathcal{A}_{i}.
$$
Because the inequality holds for all $a_i''$ in $\mathcal{A}_{i}$, for any arbitrary swap function $\sigma_{i}$
$$
\text{LHS} \geq\mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})|a_{i}=a_{i}'], \ \text{for all } a_{i}'\in \mathcal{A}_{i}
$$
Summing both sides over all $a_{i}'\in A_{i}$ and multiplying by $P_{s}(a_{i}=a_{i}')$:
$$
\sum_{a_{i}'\in A_{i}}P_{s}(a_{i}=a_{i}')\mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})]\geq \sum_{a_{i}'\in A_{i}}P_{s}(a_{i}=a_{i}')\mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}'),a_{-i})]
$$
Applying the tower rule of conditional probability we have:
$$
\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})]
$$
So we have shown $1\implies 2$.

Now we prove $2\implies 1$. Assume for all players $i$ we have $\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})], \ \text{for all swap functions } \sigma_{i}$. Assume for contradiction $s$ is not a CE. Then we have for some player $i$ and some actions $a_i'$, and $a_i''$:
$$
\mathbb{E}_{a\sim s}[u_{i}(a_{i}',a_{-i})|a_{i}=a_{i}']< \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})|a_{i}=a_{i}']
$$
Consider the swap function $\sigma_{i}^*$ defined by
$$
\sigma_{i}^*(k)=\begin{cases}
a_{i}'' & \text{if } k=a_{i}' \\ \\
k & \text{else}
\end{cases}
$$
Applying this specific swap function we find:
$$
\mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}^*(a_{i}),a_{-i})]>\mathbb{E}_{a\sim s}[u_{i}(a)]
$$
However this is a contradiction with our first assumption. Thus $s$ must be a CE.

The result from part 1 motivates the following definition for an approximate CE. We say that a joint distribution $s$ is an $\epsilon$-approximate CE if
$$
\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})]-\epsilon, \ \text{for all swap functions } \sigma_{i}.
$$
**Notation.** To reduce notational clutter, we will adopt the following shorthands. For a joint distribution $s\in\Delta(\mathcal{A})$ let $u_{i}(s)\overset{\Delta}{=}\mathbb{E}_{a\sim s}[u_{i}(a)]$ denote the expected utility of agent $i$. Next, for an action $k\in \mathcal{A}_{i}$ and joint distribution $s_{-i}\in \Delta(\mathcal{A})_{-i}$ over everyone's actions except $i$'s, let $u(k,s_{-i})\overset{\Delta}{=}\mathbb{E}_{a_{-i}\sim s_{-i}}[u_{i}(k,a_{-i})]$ denote the expected utility of agent $i$ when she follows action $k$ and others' actions are sampled according to $s_{-i}$.
**No-swap-regret dynamics**. Now, suppose that the game is repeated over $T$ rounds. On each round, all players *simultaneously* choose mixed strategies. On round $t$, player $i$ chooses a mixed strategy $p_{i,t}\in\Delta(\mathcal{A}_{i})$ via some policy $\pi_{i}$. Then player $i$'s action $\mathcal{A}_{i,t}$ is sampled from $p_{i,t}$. At the end of round $t$, player $i$ observes $\{u_{i}(k,p_{-i,t})\}_{k\in \mathcal{A}_{i}}$, where $p_{-i,t}=\bigtimes_{j\neq i}p_{j,t}$ is the product distribution of others' actions on round $t$. That is, she observes the expected utility she would have received for each possible action, having fixed the mixed strategies of the other players. The loss of player $i$ on round $t$ for choosing action $k\in \mathcal{A}_{i}$ is $\ell_{i,t}(k)=\frac{1}{2}-u_{i}(k,p_{-i,t})$. Let $\sigma_{i}:\mathcal{A}_{i}\to \mathcal{A}_{i}$ be a given swap function for player $i$. Define the swap regret $R_{i,T}^{\text{sw}}$ of player $i$ with respect to this swap function as,
$$
R_{i,T}^{\text{sw}}(\sigma_{i})=\mathbb{E}\left[ \sum_{t=1}^T\ell_{i,t}(A_{i,t})- \sum_{t=1}^T\ell_{i,t}(\sigma_{i}(A_{i,t}))\right]
$$
2. (Convergence to CE) Let $\epsilon_{T}=\max_{i\in[n]}\max_{\sigma_{i}}\frac{1}{T}R_{i,T}^{\text{sw}}(\sigma_{i})$ be the maximum time-averaged swap regret of any player $i\in [n]$ for any swap function $\sigma_{i}:\mathcal{A}_{i}\to \mathcal{A}_{i}$. Let $\bar{p}=\frac{1}{T}\sum_{t=1}^T=p_{t}$ be the time-averaged distribution of all players. Show that $\bar{p}$ is an $\epsilon_{T}$-approximate CE.
**Hint:** As each $p_t=\bigtimes_{j=1}^n p_{j,t}$ is a product distribution, we can write, $\mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]$ as shown below. (We used a similar observation when proving that no-regret dynamics converges to a CCE in class.) We have,
$$
\mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]=\frac{1}{T}\sum_{t=1}^T \mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]=\frac{1}{T}\sum_{t=1}^T \mathbb{E}_{a\sim \bar{p}}[u_{i}(A_{i,t},p_{-i,t})]
$$
We want to show that $\mathbb{E}_{a\sim s}[u_{i}(a)]\geq \mathbb{E}_{a\sim s}[u_{i}(\sigma_{i}(a_{i}),a_{-i})]-\epsilon_{T}$. First, rearranging the loss function we have: $u_i(k,p_{-i,t})=\frac{1}{2}-\ell_{i,t}(k)$. Next, the swap regret for a player $i$ and swap function $\sigma_{i}$ can be rewritten where we  bring the expectation inside the sum:
$$
R_{i,T}^{\text{sw}}(\sigma_{i})=\sum_{t=1}^T E_{A_{i,t}\sim p_{i,t}}[\ell_{i,t}(A_{i,t})- \ell_{i,t}(\sigma_{i}(A_{i,t}))]
$$
Substituting the utility we found before:
$$
\ell_{i,t}(A_{i,t})-\ell_{i,t}(\sigma_{i}(A_{i,t}))=(\frac{1}{2}-u_{i}(A_{i,t},p_{-i,t}))-(\frac{1}{2}-u_{i}(\sigma_{i}(A_{i,t}),p_{-i,t}))
$$
Which simplifies to:
$$
\ell_{i,t}(A_{i,t})-\ell_{i,t}(\sigma_{i}(A_{i,t}))=u_{i}(\sigma_{i}(A_{i,t}),p_{-i,t})-u_{i}(A_{i,t},p_{-i,t})
$$
Substituting into the swap regret equation yields:
$$
R_{i,T}^{\text{sw}}(\sigma_{i})=\sum_{t=1}^T E_{A_{i,t}\sim p_{i,t}}[u_{i}(\sigma_{i}(A_{i,t}),p_{-i,t})-u_{i}(A_{i,t},p_{-i,t})]
$$
Dividing by $T$ and rearranging we have:
$$
\frac{1}{T}R_{i,T}^{\text{sw}}(\sigma_{i})=\frac{1}{T}\sum_{t=1}^T E_{A_{i,t}\sim p_{i,t}}[u_{i}(\sigma_{i}(A_{i,t}),p_{-i,t})]-\frac{1}{T}\sum_{t=1}^T E_{A_{i,t}\sim p_{i,t}}[u_{i}(A_{i,t},p_{-i,t})]
$$
Using the hint we can simplify greatly:
$$
\frac{1}{T}R_{i,T}^{\text{sw}}(\sigma_{i})=\mathbb{E}_{a\sim \bar{p}}[u_{i}(\sigma_{i}(a_{i}),a_{-i})]-\mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]
$$
We now apply the definition of $\epsilon_{T}$. Which is $\epsilon_{T}=\max_{i\in[n]}\max_{\sigma_{i}}\frac{1}{T}R_{i,T}^{\text{sw}}(\sigma_{i})$. We want that for any player $i$ and any swap function $\sigma_{i}$ the swap-regret divided by $T$ is less than or equal to $\epsilon_{T}$. So we want $\frac{1}{T}R_{i,T}^{\text{sw}}(\sigma_{i})\leq \epsilon_{T}$. Substituting our prior value for the LHS we find:
$$
\mathbb{E}_{a\sim \bar{p}}[u_{i}(\sigma_{i}(a_{i}),a_{-i})]-\mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]\leq \epsilon_{T}
$$
Rearranging we have for all players $i$ and swap functions $\sigma_{i}$:
$$
\mathbb{E}_{a\sim \bar{p}}[u_{i}(a)]\geq \mathbb{E}_{a\sim \bar{p}}[u_{i}(\sigma_{i}(a_{i}),a_{-i})] - \epsilon_{T}
$$
Thus $\bar{p}$ satisfies the definition of an $\epsilon_{T}$-approximate CE.

3\. Describe a procedure to compute an approximate CE in any finite $n$-player general sum game. State how many iterations are required (big-O notation is sufficient), to find an $\epsilon$-approximate CE. Use your solution to part 2.

To compute the $\epsilon$-approximate CE, simulate a repeated game where each player uses a no-swap-regret learning algorithm.
First, initialize each player with a no-swap-regret learning algorithm over $A_{i}$
For each round 1 through $T$:
Each player obtains mixed strategy $p_{i,t}\in \Delta(\mathcal{A}_{i})$. $p_t$ is constructable. Then for each player $i$ and each possible action $k\in \mathcal{A}_{i}$ calculate the expected utility fixing each other players' strategies, and convert this to a loss $\ell_{i,t}(k)$. Finally each player feeds the loss back into the no-swap-regret algorithm to compute their mixed strategy for round $t+1$.
After round $T$, halt and output $\bar{p}=\frac{1}{T}\sum_{t=1}^Tp_{t}$.

Because the regret grows on the order of $\sqrt{ T }$ the regret is bounded by $O(|A_{i}|\sqrt{ T\log A })$. Thus:
$$
T\geq O(\frac{A^2 \log A}{\epsilon^2})
$$

**Problem 3** Computing NE in two player zero sum games
In this problem, you will compute NE for two player zero sum games via linear programs and no-regret dynamics (NRD). We will assume that plyer 1 has $m$ actions and player 2 has $n$ actions. Let $Q\in \mathbb{R}^{m\times n}$ denote the game's payoff matrix where $u_1(i,j)=-u_2(i,j)=Q_{i,j}$.
1\. (NE via LP) Write LPs to compute a NE in a two player zero sum game with payoff matrix $Q\in \mathbb{R}^{m\times n}$.
We know that in a two player zero sum game the NE occurs when both players play safe strategies. We made LPs to find safe strategies in HW3. Let player one play $x$ where $x$ satisfies
$$
\begin{align*}
\max \ &z \\
\text{s.t \ } z\leq \sum_{i\in [m]}&(x_{i})(Q_{i,j}) \ \forall j\in [n]\\
\sum_{i\in [m]} &x_{i}=1 \\
x_{1},&\dots,x_{m}\geq 0
\end{align*}
$$
And let player 2 play $y$ where $y$ satisfies
$$
\begin{align*}
\max \ z \\
\text{s.t \ } z\leq &\sum_{j\in [n]}(y_{j})(-Q_{i,j}) \ \forall i\in [m]\\
&\sum_{i\in [n]} y_{i}=1 \\
&y_{1},\dots,y_{n}\geq 0
\end{align*}
$$

2\. (Computing losses in NRD) Suppose that the game is repeated for multiple rounds, and on round $t$ player 1 chooses $x_t$ and player two chooses $y_t$. Write out the losses $l_{1,t}\in[0,1]^m$ and $l_{2,t}\in[0,1]^n$ which can be passed onto a policy (e.g., Hedge) so that each player can achieve no regret.
Our utilities are on $\mathbb{R}$ so we must normalize them. Construct $Q'\in [-\frac{1}{2},\frac{1}{2}]^{m\times n}$ where $Q'_{i,j}=\frac{Q_{i,j}}{2\times\max_{i,j}|Q_{i,j}|}$. We can write the losses as $l_{1,t}(i)=1/2-(Q'y_t)_i$. And $l_{2,t}(j)=1/2+(Q'^\top x_t)_j$. 

3\. (Implementation) See the Python starter code provided with this homework. Implement the following functions/classes in the file solve_zero_sum_games.py.
(a) compute_tpzsg_ne_via_lp. Using your solution to part 1, write LPs to compute a Nash equilibrium of a two-player zero-sum game. The input to this function is a matrix Q, which denotes the payoff matrix Q.
(b) compute_tpzsg_approx_ne_via_nrd. Using your solution to part 2, implement no-regret dynamics to compute an $\epsilon$-approximate NE of a ZSG, using Hedge as the no-regret policy for both agents. The inputs to this function are a matrix Q and a scale eps, which respectively denote the payoff matrix Q and the approximation parameter $\epsilon$. Run NRD for num_iters iterations with learning rates eta_1 and eta_2 for Player 1 and Player 2 respectively. Using these values is necessary to obtain the exact outputs produced by our implementation.
To implement NRD, you will also need to implement Hedge. You are encouraged to follow the template in the provided Python class Hedge. You may instantiate Hedge objects with the appropriate learning rates when implementing NRD; at the beginning of each round invoke get_pt to obtain the action probabilities for that round; at the end of the round, invoke update to update the cumulative losses (the starter code shows you how to do this). If you choose to follow this template, implement the following two methos under the hedge class. 
(c) update. Given the input losses_for_curr_round, which denotes the losses $l_t$ in round $t$, update the cumulative losses for each action via the attribute self.cumulative_losses.
(d) get_pt. Compute the probability distribution for the current round based on the cumulative losses so far. The learning rate is stored in the attribute self.eta.


```
Game 1: random_zero_sum_game_3_4 (m=3, n=4)
    - Computing NE via LP
        - Player 1 NE strategy: [0.8665997993981946, 0.0, 0.1334002006018054]
        - Player 2 NE strategy: [0.4704112337011033, 0.5295887662988967, 0.0, 0.0]
        - Time taken: 0.0079s
    - Computing an 0.005-approxiate NE via no-regret dynamics
        - Player 1 approx NE strategy: [0.8638521877529196, 0.002039833361305344, 0.13410797888577505]        
        - Player 2 approx NE strategy: [0.46951323796193245, 0.527527596508099, 0.0013688907120900048, 0.0015902748178784928]
        - Approximation to NE: 0.0010924908338786135.   Is smaller than 0.005? Yes.
        - Time taken: 27.5511s

Game 2: odd_vs_even (m=2, n=2)
    - Computing NE via LP
        - Player 1 NE strategy: [0.5833333333333334, 0.41666666666666663]
        - Player 2 NE strategy: [0.5833333333333334, 0.41666666666666663]
        - Time taken: 0.0046s
    - Computing an 0.005-approxiate NE via no-regret dynamics
        - Player 1 approx NE strategy: [0.5831610774584426, 0.41683892254155736]
        - Player 2 approx NE strategy: [0.5843027498261072, 0.41569725017389275]
        - Approximation to NE: 0.0006061357895128239.   Is smaller than 0.005? Yes. 
        - Time taken: 14.0142s

Game 3: blotto_3_3 (m=10, n=10)
    - Computing NE via LP
        - Player 1 NE strategy: [0.0, 0.0, 0.0, 0.0, 0.33333333333333337, 0.3333333333333333, 0.0, 0.0, 0.33333333333333337, 0.0]
        - Player 2 NE strategy: [0.0, 0.0, 0.0, 0.0, 0.33333333333333337, 0.3333333333333333, 0.0, 0.0, 0.33333333333333337, 0.0]
        - Time taken: 0.0050s
    - Computing an 0.005-approxiate NE via no-regret dynamics
        - Player 1 approx NE strategy: [0.0002851182567127972, 0.0002851182567127972, 0.0002851182567127972, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.21948218642364736]
        - Player 2 approx NE strategy: [0.0002851182567127972, 0.0002851182567127972, 0.0002851182567127972, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.12994374313436904, 0.21948218642364736]
        - Approximation to NE: 0.0004276773850691979.   Is smaller than 0.005? Yes.
        - Time taken: 50.3699s

Game 4: random_zero_sum_game_15_12 (m=15, n=12)
    - Computing NE via LP
        - Player 1 NE strategy: [0.2085791315353626, 0.1384266052667648, 0.06213374071535194, 0.0, 0.0, 0.0077170625763085, 0.01598380062728999, 0.0, 0.0, 0.20206914686922903, 0.0, 0.0, 0.27173138887182574, 0.09335912353786745, 0.0]
        - Player 2 NE strategy: [0.16050139724997073, 0.0, 0.2219438011037298, 0.09067445148774778, 0.03986300041779266, 0.11005742260550981, 0.0, 0.0, 0.0, 0.05760002423921376, 0.13254188954739887, 0.1868180133486367]  
        - Time taken: 0.0082s
    - Computing an 0.005-approxiate NE via no-regret dynamics
        - Player 1 approx NE strategy: [0.20772792945323934, 0.13902358846259671, 0.06433397031742127, 0.0002476208274591877, 0.001659363892646707, 0.01290124325244939, 0.011748768449828795, 0.002908217956359526, 0.0001978359299037598, 0.19642686501517567, 0.0011380126389367153, 0.00015689498435592585, 0.26770597550916225, 0.09357987338482963, 0.0002438399256351419]
        - Player 2 approx NE strategy: [0.16105202256935083, 0.0005970832940078018, 0.2192680010619753, 0.09136586500926208, 0.04166098746423476, 0.10931919376128815, 0.0005460940950196085, 0.0018651148016051767, 0.0004239283707627096, 0.05203096084300154, 0.1354030858877612, 0.18646766284173086]
        - Approximation to NE: 0.0006398988150594156.   Is smaller than 0.005? Yes.
        - Time taken: 74.5229s
```

**Problem 4** On the Gale-Shapley algorithm
1\. (Execution of Gale-Shapley) Let $\mathcal{F}=\{a,b,c\}$ be a set of firms and let $\mathcal{W}=\{x,y,z\}$ be a set of workers. Consider the following preferences.
$$
p_{a}=y\succ_{a} x \succ_{a} z, \ \ \ p_{b}=x\succ_{b} y \succ_{b} z, \ \ \ p_{c}=x\succ_{c} z \succ_{c} y.
$$
$$
p_{x}=a\succ_{x} b\succ_{x} c, \ \ \ p_{y}=b\succ_{y} a \succ_{y} c, \ \ \ p_{z}=c\succ_{z} a \succ_{z} b.
$$
Execute the firm-proposing version of the Gale-Shapley algorithm and compute the matching returned. Note that the order in which you pick the firm to propose does not matter as it will all eventually terminate at the same matching (Why?). You may use the following template for your solution.

| Round | Proposal in current round | Matches after proposal                                           | Unmatched       |
| ----- | ------------------------- | ---------------------------------------------------------------- | --------------- |
| 0     |                           |                                                                  | $a,b,c \ x,y,z$ |
| 1     | $a \rightarrow y$         | $a\leftrightarrow y$                                             | $b,c \ x,z$     |
| 2     | $b\to x$                  | $a\leftrightarrow y, \ b\leftrightarrow x$                       | $c \ z$         |
| 3     | $c\to x$                  | $a\leftrightarrow y, \ b\leftrightarrow x$                       | $c \ z$         |
| 4     | $c\to z$                  | $a\leftrightarrow y, \ b\leftrightarrow x, \ c\leftrightarrow z$ |                 |
2\. (Properties of Gale-Shapley) In this question, you will prove some properties about the Gale-Shapley algorithm we discussed, but did not prove, in class.
(a) We say that a firm $f$ is attainable for a worker $w$ if there exists a stable matching $\mu$ with $\mu(f)=w$. We can similarly define attainability for workers. Consider the firm-proposing version of the Gale-Shapley algorithm. Prove that each worker is matched to her least preferred attainable firm.
Hint. You may use a proof by contradiction. You will need to use the fact that in the Gale-Shapley algorithm, each firm is matched to its most preferred attainable worker.

Assume for contradiction that there is some worker Bob assigned by the Gale-Shapley algorithm to a firm Google, and there is another stable matching $S$ where Bob is paired with a less preferable firm Meta. Let us say that in $S$ Google is paired to Dave. Because Google paired to Bob in the actual result we know that Google prefers Bob to Dave. And by assumption we know Bob prefers Google to Meta. Therefore in $S$ the matching of Bob to Meta and Dave to Google is not stable because Bob and Google prefer each other to their partners in the matching. However this is a contradiction because we assumed $S$ was stable. Therefore we have shown that each worker is matched to her least preferred attainable firm.

(b) Show, via a counter example, that the firm-proposing version of the Gale-Shapley algorithm is not incentive-compatible for the workers. That is, a worker can get a better match by misreporting her preferences (even when all firms and all other workers are reporting truthfully).

 Let $\mathcal{F}=\{a,b,c\}$ be a set of firms and let $\mathcal{W}=\{x,y,z\}$ be a set of workers. Consider the following preferences.
$$
p_{a}=x\succ_{a} y \succ_{a} z, \ \ \ p_{b}=x\succ_{b} z \succ_{b} y, \ \ \ p_{c}=z\succ_{c} x \succ_{c} y.
$$
$$
p_{x}=c\succ_{x} b\succ_{x} a, \ \ \ p_{y}=c\succ_{y} b \succ_{y} a, \ \ \ p_{z}=a\succ_{z} b \succ_{z} c.
$$
And consider the fake preference $p_{x'}=c\succ_{x'} a\succ_{x'} b$. Running the algorithm with $p_x$ we find that $x$ is matched with $b$. However running the algorithm with $p_{x'}$ we find $x$ is matched with $c$. By pretending to prefer $a$ to $b$ (when this is false) $x$ is able to match with $c$ instead of matching with $b$ when being truthful. By counterexample this shows the Gale-Shapley algorithm is not incentive-compatible for workers.

Run with $p_{x}$:

| Round | Proposal in current round | Matches after proposal                                           | Unmatched       |
| ----- | ------------------------- | ---------------------------------------------------------------- | --------------- |
| 0     |                           |                                                                  | $a,b,c \ x,y,z$ |
| 1     | $a \rightarrow x$         | $a\leftrightarrow x$                                             | $b,c \ x,z$     |
| 2     | $b\to x$                  | $b\leftrightarrow x$                                             | $a,c \ y,z$     |
| 3     | $c\to z$                  | $c\leftrightarrow z, \ b\leftrightarrow x$                       | $a \ y$         |
| 4     | $a\to y$                  | $c\leftrightarrow z, \ b\leftrightarrow x, \ a\leftrightarrow y$ |                 |

Run with $p_{x'}$:

| Round | Proposal in current round | Matches after proposal                                           | Unmatched       |
| ----- | ------------------------- | ---------------------------------------------------------------- | --------------- |
| 0     |                           |                                                                  | $a,b,c \ x,y,z$ |
| 1     | $a \rightarrow x$         | $a\leftrightarrow x$                                             | $b,c \ x,z$     |
| 2     | $b\to x$                  | $a\leftrightarrow x$                                             | $b,c \ y,z$     |
| 3     | $c\to z$                  | $c\leftrightarrow z, \ a\leftrightarrow x$                       | $b \ y$         |
| 4     | $b\to z$                  | $b\leftrightarrow z, \ a\leftrightarrow x$                       | $c \ y$         |
| 5     | $c\to x$                  | $c\leftrightarrow x, \ b\leftrightarrow y$                       | $a \ z$         |
| 6     | $a\to y$                  | $c\leftrightarrow x, \ b\leftrightarrow y$                       | $a \ z$         |
| 7     | $a\to z$                  | $c\leftrightarrow x, \ b\leftrightarrow y, \ a\leftrightarrow z$ |                 |

**Problem 5** Matching by compatibility
A set of $n$ firms and $n$ workers wish to be matched to each other. Suppose there exists a matrix $A\in \mathbb{R}_{+}^{n\times n}$, where $A_{i,j}$ represents the compatibility between firm $i$ and worker $j$. We will assume that each entry of this matrix is unique, i.e., $A_{i,j}\neq A_{i',j'}$ for all $(i,j)\neq (i',j')$. Each firm prefers a more compatible worker to a less compatible one, and vice versa for workers. That is,
$$
A_{i,j}>A_{i,j'} \iff j\succ_{i} j' \text{ for all firms } i
$$
$$
A_{i,j}>A_{i',j} \iff i\succ_{j} i' \text{ for all workers } j
$$
1\. (Maximum compatible matching.) Consider the matching which maximizes the compatibility, i.e $\sum_{i=1}^n A_{i,\mu(i)}$, among all possible matchings $\mu$. This is the maximum weight bipartite matching between firms and workers, where the weights are given by $A$. State if the following statements are true or false. If true, outline a proof/explanation and if false, provide a counter-example.
(a) (Uniqueness) A maximum compatible matching exists uniquely.
The maximum compatible matching need not be unique. Consider a small counterexample: $A_{1,1}=1,A_{1,2}=2,A_{2,1}=3,A_{2,2}=4$. All possible matchings yield a compatibility of 5. Thus there is not a unique maximum compatible matching.

(b) (Stability) A maximum compatible matching is always stable.
A maximum compatible matching is not always stable. Consider a small counterexample: $A_{1,1}=1,A_{1,2}=3,A_{2,1}=4,A_{2,2}=5$. The maximum compatible matching is achieved by pairing (1,2), and (2,1) which grants compatibility $3+4=7$. However, this is not stable because pairing (2,2) is required for stability, but the (1,1) and (2,2) matching only grants $1+5=6$ compatibility.

(c) (Incentive-compatibility) Suppose that we (mechanism designer) did not know the matrix $A$ a priori and have to rely on the firms to report the compatibility scores. In particular, firm $i$ will report $n$ values $\{B_{i,j}\}_{j\in[n]}$ (not necessarily truthfully), where $B_{i,j}$ represents $A_{i,j}$. We then return a maximum compatible matching. In this setting, each firm $i$ is incentivized to report the compatibility values truthfully (i.e., $B_{i,j}=A_{i,j}$ for all $j$) regardless of the other firms' reports.

Firms are incentivized to inflate their scores if they want to increase the weighting of their preferences in crafting the matching. Assume that all firms except firm $i$ report scores truthfully. Say the matrix $A$ is: $A_{1,1}=1,A_{1,2}=3,A_{2,1}=4,A_{2,2}=5$. The matching that maximizes compatibility is (1,2), and (2,1) which grants compatibility $3+4=7$. However, firm 2 would prefer to be matched with worker 2. If firm 2 reported $B_{2,2}=10$ then suddenly the matching (1,1) and (2,2) maximizes compatibility with a score of $1+10=11$.

2. (Stable matching.) Suppose that we instead wish to find a stable matching between the firms and the workers. State if the following statements are true or false. If true, outline a proof/explanation and if false, provide a counter-example.
(a) (Uniqueness) Under the above model for preferences, a stable matching exists uniquely.
True. Consider an arbitrary compatibility matrix $A$. Because each entry is a unique real number there is some pairing $(i,j)$ with the greatest combability score, $t$. Assume for contradiction there is some stable matching that does not pair $i$ with $j$. For the matching to be stable then either $i$ or $j$ is paired with some $k$ such that $A_{i,k}>t$ or $A_{j,k}>t$. However we know that $t$ is the greatest compatibility score in the matrix $A$. Therefore there is no stable matching that does not pair $i$ with $j$. Now we know $i$ must be paired with $j$ in any stable matching. Consider the subproblem without worker $i$ and firm $j$ of pairing $n-1$ workers with $n-1$ firms and the relevant $A\in \mathbb{R}^{n-1\times n-1}$. We can repeatedly find the pair with the greatest compatibility score and pair them up, while being sure we are not missing any stable matchings. When we reach the subproblem with $n=1$ we can only pair up the final worker and final firm. By completing this process we have created a matching such that we are sure no other stable matchings exist. Thus, if this matching is stable it is unique. Therefore we have proven a stable matching exists uniquely.

(b) (Incentive-compatibility) Suppose that we need to rely on the firms to report the compatibility scores, similar to part 1c. In this setting, each firm is incentivized to report the compatibility values truthfully regardless of the other firms' reports.

Because scores are unique we can create a ranking for each firm and for each worker that remains faithful to the condition that firms and workers prefer pairings that have a higher compatibility score. If the firm-proposing version of the Gale-Shapley algorithm is used on these rankings to find the stable matching then it is DSIC for firms by theorem shown in class. That is, the best strategy for firms is to report their preferences truthfully. 