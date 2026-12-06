---
title: "Taller Than Smith Is: Continuations on Top of Muskens's Logic"
date: 2026-11-29T22:00:00-05:00
draft: false
math: true
description: "That a degree-free semantics for English comparatives can be built from two borrowed tools, Muskens's relational logic TT2 for the meanings and Barker and Shan's continuations for the syntax, and where the seam between them shows."
images:
  - "images/og/continuations-meet-muskens.png"
tags: ["formal-semantics", "nlp"]
sides: ["academic"]
keywords: ["comparatives", "continuations", "muskens", "tt2", "relational type theory", "lambek calculus", "categorial grammar", "comparative deletion", "trans-world scales", "degree semantics", "cresswell", "barker and shan"]
---

Consider the sentence *Orcutt is taller than Smith is*. Nobody has ever had trouble understanding it, and yet it hides (at least) two small puzzles. The first is that something has gone missing at the end: the sentence means *Orcutt is taller than Smith is tall*, but nobody says that, and the full version actually sounds wrong. The second is that the two halves of the comparison need not be evaluated at the same moment, or even in the same world. *Orcutt is taller than Smith might be* compares Orcutt as he is with Smith as he might have been. My [dissertation](https://stacks.stanford.edu/file/druid:zd767rn6093/djalali_diss_final-augmented.pdf) (Stanford, 2015) was, in large part, an argument that both puzzles become easy if you pair two tools that had not, as far as I know, been paired before: <a href="#ref-muskens1995">Muskens's (1995)</a> relational type logic TT2 for the meanings, and <a href="#ref-barker2013">Barker's (2013)</a> continuations for the syntax. In what follows I want to show how the two fit together, and (because the voice of a dissertation is a confident one) where they don't.

## Why bother leaving degrees behind

The standard semantics of comparatives treats degrees as objects. *Tall* relates an individual to a degree of height, and *Orcutt is taller than Smith* says that the maximal degree to which Orcutt is tall exceeds the maximal degree to which Smith is. It works, for the most part, but it pays for its generality by assuming degrees everywhere, including in sentences that never mention a measurement. I took my cue from <a href="#ref-sapir1944">Sapir (1944)</a>, who observed that judgments like "A is larger than B" are made long before anyone can say "A is twice as large as B." Grading comes first; measuring presupposes it. Compare the following.

1. *Orcutt is taller than Smith or Jones*
2. *Orcutt is five feet taller than Smith*

The second needs a measurement (five feet). The first needs only an ordering: who has more height than whom. The point I wanted to make was this: a semantics of comparatives should refer to measurements only when a sentence does, and should otherwise get by on orders. I was hardly the first to want a degree-free account (<a href="#ref-klein1980">Klein 1980</a>, <a href="#ref-larson1988">Larson 1988</a> and <a href="#ref-vanrooij2008">van Rooij 2008</a> got there before me, to name just a few). What I added was a particular choice of logic and a particular choice of syntax, and the claim that the choice matters.

## The meaning side: Muskens's TT2

Montague's intensional logic, and Gallin's TY2 after it, interpret a typed lambda calculus over *functions*: a one-place predicate denotes a function from entities to truth values, a two-place predicate a function into such functions, and so on. TT2 (which might be thought of as a streamlined version of Gallin's TY2) interprets the same calculus over *relations*. It has two basic types, $e$ for entities and $s$ for indices (world/time pairs), and a complex type $(\alpha_1 \ldots \alpha_n)$ for every sequence of types. There is no type $t$; the empty sequence $()$ is the type of formulas. Domains are built like this:

$$
D_{(\alpha_1 \ldots \alpha_n)} = \mathcal{P}(D_{\alpha_1} \times \cdots \times D_{\alpha_n})
$$

So a term of type $(e)$ denotes a set of entities, a term of type $(es)$ (the type I give adjectives like *tall*) denotes a set of entity/index pairs, and $D_{()} = \mathcal{P}(\{\emptyset\}) = \{0, 1\}$, which is just the von Neumann definition of the two truth values. Application is not function application but the *slice* of a relation: applying $A$ to $B$ fixes the first position of $A$'s relation to $B$'s value and returns what is left over. Lambda abstraction is the inverse procedure.

On the face of it this looks like a change of bookkeeping and nothing more. It turned out to matter twice over. First, entailment becomes plain set inclusion, $\Gamma \models \Delta$ just in case $\bigcap_{A \in \Gamma} [\![A]\!] \subseteq \bigcup_{B \in \Delta} [\![B]\!]$, and the Booleans at every type are just intersection, union and complement, with none of the point-wise definitions functional frames force on you. Second (and this is the reason I chose it), an *ordering of individuals across worlds* is simply a set of four-tuples. <a href="#ref-cresswell1976">Cresswell (1976)</a> had argued that comparatives compare things *in* worlds, so that the objects being ordered are entity/world pairs rather than bare entities. In TT2 such a trans-world scale is an ordinary element of $D_{(eses)}$, and nothing has to be curried to get it there.

## The syntax side: a Lambek calculus with continuations

For the syntax I used the associative Lambek calculus, a Gentzen-style sequent calculus whose proofs, by the Curry–Howard correspondence, double as semantic derivations (elimination rules are function application, introduction rules are abstraction). To it I added <a href="#ref-barker2013">Barker's (2013)</a> continuation mode, which gives the grammar two ways to combine expressions: *merge* ($\Gamma \cdot \Delta$, ordinary adjacency) and *scope* ($\Gamma \circ \Delta$, "$\Gamma$ takes scope over $\Delta$"). One structural rule links them:

$$
\Gamma(\Delta) \;\equiv\; \Delta \circ \lambda\alpha.\,\Gamma[\alpha]
$$

Roughly, as Barker puts it, if a structure contains a smaller structure $\Delta$, then $\Delta$ can take scope over the rest of it, where "the rest of it" is a *gapped* structure. That is quantifying-in (or quantifier raising, depending on your upbringing) done inside the proof theory instead of at a separate level of logical form. The textbook case is *Every man loves some woman*. Continuize the object gap first and *some woman* takes narrow scope; continuize the subject gap first and it takes wide scope:

$$
\forall x\,(\mathit{man}(x) \to \exists y\,(\mathit{woman}(y) \land \mathit{love}(x)(y)))
\qquad
\exists y\,(\mathit{woman}(y) \land \forall x\,(\mathit{man}(x) \to \mathit{love}(x)(y)))
$$

Both derivations use the same lexicon and the same rules; only the order in which the gaps are continuized differs. Keep that idea (a gap that something else fills from outside) in mind; it does most of the work below.

## First attempt: phrasal comparatives without continuations

The fourth chapter of the dissertation handled *phrasal* comparatives (*Orcutt is taller than Smith*) without continuations at all. Following <a href="#ref-larson1988">Larson (1988)</a>, I treated *taller* as a kind of transitive verb and *than Smith* as its quasi-object. The comparative morpheme was

$$
\textit{-er} : A\backslash(A/PP) : \lambda P\lambda Q\lambda x\,(Q\,\lambda y\,(\delta(P)(x)(y)))
$$

where $\delta$ maps an adjective meaning of type $(es)$ to a three-place relation of type $(ees)$, an ordering of individuals at an index. *Taller* and *find* end up with the same semantic type, *than Smith* and *Smith* with the same type, and the derivation bottoms out in

$$
\textit{Orcutt is taller than Smith} \;\rightsquigarrow\; \delta(\mathit{tall})(o)(s)
$$

which denotes the set of indices at which Orcutt has more height than Smith. No degrees, no covert operators at logical form, and a pleasingly Spartan lexicon. It also, as the next chapter had to admit, could not be the whole story.

## Where the phrasal analysis runs out

Clausal comparatives (*Orcutt is taller than Smith is*) break it in two ways. The first is that they allow two different adjectives, as in *Orcutt is taller than Smith is wide*, and an entry for *-er* that mentions a single adjective $P$ has nowhere to put the second. The second is that they allow comparisons across indices:

1. *Orcutt is taller than Smith might be*
2. *Orcutt was taller than Smith is*
3. *Orcutt might be taller than Smith was*

The relation $\delta(P)$ has exactly one index argument, so it can only ever compare Orcutt and Smith at the same index. (<a href="#ref-heim2006">Heim (2006)</a> saw this coming: generalizing Larson's analysis to clausal comparatives, she wrote, seems to need entries for comparative adjectives that manipulate "not just one time/world parameter but two.")

So I gave *-er* two adjectives and two indices. The new entry is

$$
\textit{-er} : \lambda P'\lambda Q\lambda P\lambda v\lambda x\lambda w\,\big(Q\,\lambda y\lambda u\,(\Delta(P', P)(x)(w)(y)(u))(v)\big)
$$

where $\Delta$ now maps a *pair* of adjective meanings to a four-place relation of type $(eses)$: an ordering of entity/index pairs, which is to say a trans-world scale. I write $x @ w \succ_H y @ u$ for "$x$ has more height at $w$ than $y$ has at $u$," and require of the height scale what you would hope (irreflexivity, duality between $\succ_H$ and $\prec_H$, transitivity and totality, with an indifference relation that is an equivalence), so that $\succ_H$ comes out a strict weak order over $D_e \times D_s \times D_e \times D_s$. This is exactly where the relational frames pay for themselves: the scale is one set of four-tuples, and a model of it is as easy to write down as $\{\langle o, w, s, u\rangle, \langle s, u, j, v\rangle, \langle o, w, j, v\rangle\}$.

The clause under *than* gets the Larsonian treatment. A null adjective is hypothesized inside *Smith is ∅* and then discharged, so that *Smith is* comes out a noun-like phrase whose meaning is the generalized quantifier $\lambda P\,(P(s))$. *Orcutt is taller than Smith is wide* then goes through with nothing new, yielding $\lambda w\,(\Delta(\mathit{tall}, \mathit{wide})(o)(w)(s)(w))$. (What that *means*, for two different adjectives, I left to future work. I will come back to that.)

## Where the two tools meet

Now for the missing adjective. The textbook move is ellipsis: delete the second *tall* under identity with the first. I opted instead for the continuation mode, plus one phonetically null lexical item I called COMPGAP. The derivation of *Orcutt is taller than Smith is* runs as follows. Both adjective positions start out as null expressions, giving the frame *Orcutt is ∅-er than Smith is ∅*. Continuizing the first gap lifts the sentence to $\lambda X\,(\textit{Orcutt is } X\textit{-er than Smith is } \varnothing)$, and continuizing the second lifts it again to $\lambda Y\,\lambda X\,(\textit{Orcutt is } X\textit{-er than Smith is } Y)$, an expression still waiting for two adjectives. COMPGAP then takes that two-gap meaning and turns it into a one-gap meaning, and *tall* fills the one gap. Everything rests on the meaning I gave COMPGAP, which is nothing more exotic than a reduplicator:

$$
\text{COMPGAP} = \lambda\kappa\lambda P\,(\kappa\,P\,P)
$$

Feed it the two-gap comparative and then *tall*, and beta reduction does the rest:

$$
\begin{aligned}
&\mathit{tall}\,\big(\lambda\kappa\lambda P\,(\kappa P P)\,(\lambda P'\lambda P\lambda w\,(\Delta(P, P')(o)(w)(s)(w)))\big)\\
&\Leftrightarrow\; \mathit{tall}\,\big(\lambda P\,(\lambda w\,(\Delta(P, P)(o)(w)(s)(w)))\big)\\
&\Leftrightarrow\; \lambda w\,(\Delta(\mathit{tall}, \mathit{tall})(o)(w)(s)(w))
\end{aligned}
$$

That term denotes $\{w \in D_s \mid o @ w \succ_H s @ w\}$, the indices at which Orcutt has more height than Smith has at that same index. In other words, comparative deletion is not deletion at all. It is one adjective, consumed twice, by a combinator (Curry's $\mathbf{W}$, more or less) that has been sitting in the logician's toolbox for the better part of a century. (Of course there is nothing new under the sun.) And notice that neither tool could have done this alone. The continuations supply the two gaps and the means to abstract over them from outside the sentence; TT2 supplies a value for $\Delta(\mathit{tall}, \mathit{tall})$ that is a single, well-behaved set of four-tuples, so that "the same adjective in both gaps" means "the same trans-world scale on both sides."

The modal cases fall out of the same derivation with a different verb under *than*. Give *might be* the entry $\lambda P\lambda Q\lambda w\,\exists u\,(Rwu \land Q\,P\,u)$, with $R$ a metaphysical accessibility relation, and *Orcutt is taller than Smith might be* comes out as

$$
\lambda w\,\exists u\,\big(Rwu \land \Delta(\mathit{tall}, \mathit{tall})(o)(w)(s)(u)\big)
\;=\;
\{w \mid \exists u\,(Rwu \land o @ w \succ_H s @ u)\}
$$

Orcutt at the actual index, Smith at some accessible one, compared on one scale. (If you go and read the dissertation, the formula printed at (5.51a) has a $w$ where that last $u$ should be. The derivation in Figure 5.8 and the set it denotes both have it right, so I will plead a typo rather than a theory.)

## Getting the phrasal case back for free

There was one more payoff, and to my mind at least it was the most satisfying one. With the two-adjective, two-index entry in hand, I no longer needed the phrasal entry from chapter 4 at all. A phrasal comparative is derived exactly like a clausal one (same *-er*, same continuations, same COMPGAP) except that *than* is the prepositional *than* that takes *Smith* directly rather than the clausal *than* that takes *Smith is*. The result is the same term, $\lambda w\,(\Delta(\mathit{tall}, \mathit{tall})(o)(w)(s)(w))$, so *Orcutt is taller than Smith* and *Orcutt is taller than Smith is* come out logically equivalent without any bridging axiom tying a three-place $\delta$ to a four-place $\Delta$. That is one answer to a question <a href="#ref-heim1985">Heim (1985)</a> had asked thirty years earlier, namely "whether phrasal comparatives, or at least some of them, should be analyzed as elliptical variants of clausal ones." My answer was yes, more or less, provided that "elliptical" is allowed to mean "continuized."

## What it cost

I would be misrepresenting the thing if I stopped there, because the grammar over-generates, and the dissertation says so. Comparative deletion is obligatory in English, but continuations are optional, so nothing stops the grammar from skipping COMPGAP and deriving *#Orcutt is taller than Smith is tall* directly. <a href="#ref-barkershan2013">Barker and Shan</a> note that continuations in general have an over-generation problem and sketch ways to constrain them; I did not adopt any of them. Worse, the general entry for *-er* (the one that made the phrasal case free) also licenses *#Orcutt is taller than Smith wide*, with the meaning of *Orcutt is taller than Smith is wide*. That one is not the continuations' fault at all; it is the price of an *-er* that looks for two adjectives independently. Add to this a third homophonous form of *be* and two homophonous forms of *than* (<a href="#ref-hankamer1973">Hankamer 1973</a> gave me cover for the latter), and the Spartan lexicon is looking somewhat less Spartan. Granted, every analysis of comparatives pays somewhere. I would still rather pay in a transparent grammar where you can point at the exact entry that misfires than in covert operators at logical form whose misbehavior is harder to locate.

And the inter-adjectival cases, *Orcutt is more intelligent than Smith is handsome* and its cousins, I parked under future work, along with the cross-polar anomalies and comparisons of deviation that come with them. The derivations go through; what $\Delta(\mathit{intelligent}, \mathit{handsome})$ ought to denote, I did not say. As far as my publication list is concerned, the future work section is still, a decade on, future work. Then again, that is what future work sections are for.

<h2 id="references">References</h2>

<ul class="references">
  <li id="ref-barker2013"><strong>Barker, C.</strong> "Scopability and sluicing." <em>Linguistics and Philosophy</em>, 36, 187–223. 2013.</li>
  <li id="ref-barkershan2013"><strong>Barker, C.</strong> and Chung-chieh Shan. <em>Continuations and Natural Language</em>. Oxford Studies in Theoretical Linguistics (cited in the dissertation as under contract, 2013).</li>
  <li id="ref-cresswell1976"><strong>Cresswell, M. J.</strong> "The semantics of degree." In Barbara H. Partee, ed., <em>Montague Grammar</em>. Academic Press. 1976.</li>
  <li id="ref-djalali2015"><strong>Djalali, A. J.</strong> <a href="https://stacks.stanford.edu/file/druid:zd767rn6093/djalali_diss_final-augmented.pdf" target="_blank" rel="noopener noreferrer"><em>The syntax and semantics of ordinary comparative constructions in English</em></a>. PhD dissertation, Stanford University. 2015.</li>
  <li id="ref-gallin1975"><strong>Gallin, D.</strong> <em>Intensional and Higher Order Modal Logic</em>. North-Holland. 1975.</li>
  <li id="ref-hankamer1973"><strong>Hankamer, J.</strong> "Why there are two than's in English." <em>Proceedings of the 8th Annual Meeting of the Chicago Linguistic Society</em>. 1973.</li>
  <li id="ref-heim1985"><strong>Heim, I.</strong> "Notes on comparatives and related matters." University of Texas. 1985.</li>
  <li id="ref-heim2006"><strong>Heim, I.</strong> "Remarks on comparative clauses as generalized quantifiers." MIT. 2006.</li>
  <li id="ref-klein1980"><strong>Klein, E.</strong> "A semantics for positive and comparative adjectives." <em>Linguistics and Philosophy</em>, 4, 1–45. 1980.</li>
  <li id="ref-larson1988"><strong>Larson, R.</strong> "Scope and comparatives." <em>Linguistics and Philosophy</em>, 11, 1–26. 1988.</li>
  <li id="ref-muskens1995"><strong>Muskens, R.</strong> <em>Meaning and Partiality</em>. CSLI Publications and FoLLI. 1995.</li>
  <li id="ref-sapir1944"><strong>Sapir, E.</strong> "Grading: A study in semantics." <em>Philosophy of Science</em>, 11, 93–116. 1944.</li>
  <li id="ref-vanrooij2008"><strong>van Rooij, R.</strong> "Comparatives and quantifiers." In O. Bonami and P. Cabredo Hofherr, eds., <em>Empirical Issues in Syntax and Semantics</em>, 7. 2008.</li>
</ul>
