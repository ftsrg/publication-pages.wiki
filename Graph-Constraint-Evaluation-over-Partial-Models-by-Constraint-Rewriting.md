This page discusses the measurement for the paper "Graph Constraint Evaluation over
Partial Models by Constraint Rewriting".

# Target Metamodel
# Representation of MAVO uncertainty
In our approach, standard Ecore models are used to define
partial models enriched with special annotations on model elements which are
adapted from [1]. A simple metamodel for partial modeling is visible below. This partial model representation has three important characteristics:
(1) Reference elements represents the objects of the base model. (2) The uncertainty annotations are added to the objects by may, set, variable references, and
to the partial model itself by the open attribute. (3) Finally, the new reference
helps gain more control over the open uncertainty: new contains prototypical
elements for each concrete (non-abstract) class of the metamodel that can be
instantiated if *open* is true.

![](https://github.com/FTSRG/publication-pages/wiki/QueryOnPartialModel/mavodsl.png)

# Representation of Uncertainty

In our approach, must- and may-matches are calculated by (1) constructing uncertain model indexers, which collect the possible and necessary
elements of the concretizations, and (2) deriving approximated patterns with the help of uncertain model indexers. These patterns can be evaluated over partial models as a regular graph pattern matching problem, and the matches are interpreted as may- and must-matches of the original pattern p with MAVO semantics.

## Modal Indexing of Partial Model Elements
Similarly to the role of model indexers in graph query tools, an uncertain property indexer for a partial model *P* collects basic properties of each model *M*
that *M∈ P*. In our approach four properties are indexed: (1) what can be
the objects (2) what can be the types of objects in the model
(3) what are the references between objects, and (4) what
attribute values can be in the model. In the following, we describe
how those basic properties can be over- and under-approximated by appropriate
graph patterns.

### Object existence
First, the set of objects in a concertized model (*[[Objects]]*)
are either objects that are present in the base graph model (referred to by ele-
ments) or newly created objects (contained by new). As defined in Section 2.3, an
object in the base model *[[B]]* not marked by may label must exist in every con-
crete model, which makes them a good under-approximation for *o ∈ [[Objects]]*.
Additionally, a concretization may contain (1) objects labelled by may, or (2)
newly created objects represented by the prototype objects contained by new.
This over-approximates the objects in *[[Objects]]*. Graph patterns calculating
those approximations are illustrated in Figure 4a.

```java
pattern mustExist(p,e){
  elements(p,e);
  neg find may(p,e);
}

pattern mayExist(p,e){
  open(p,true);
  new(p,e);
} or {
  elements(p,e);
  may(p,e);
} or {
  find mustExist(p,e);
}
```

### Equivalence
An object of the base model not labeled by set will represent a
unique single object in all concretizations. Therefore, variables o 1 and o 2 referring
to this object must be equals (creating *[[o1 = o2 ]]*). For over-approximation there
are three other options: (1) an object labelled by set may still refer to a single
object, (2) a var object may be merged to another object wit the same type thus
making them equal, and two symbolic new object may refer to the same newly
created one. Matching on those criteria makes a good over-approximation for
*[[o1 = o2 ]]*. Patterns for equivalence checking are illustrated below.

```java
pattern mustEqual(p,e1,e2) {
  elements(p,e1);
  e1 == e2;
  neg find may(p,e1);
  neg find set(p,e1); }

pattern mayEqual(p,e1,e2) {
  set(p,e1); e1 == e2;
} or {
  var(p,e1);
  complatible(e1,e2);
} or{
  var(p,e2);
  complatible(e1,e2);
} or{
  open(p,true);
  new(p,e1);
  e1 == e2;
} or {
  find mustEqual(p,e1,e2);
}
```

### Types
As the type of an object cannot change during refinement or creation,
a type predicate can be simply evaluated by checking *C(o)*.

### References and Attributes.
The indexing of potential and necessary ref-
erences and attributes is a more complex, as illustrated in the pattern template
in below. First, *[[R(s,t)]]* must hold if there is reference in the base model be-
tween two elements that must exist. However, possible pairs of objects included
in an over-approximation of *R(s,t)* have to satisfy several structural constraints: (1) s and t are objects that may exist, (2) s and t have the
correct types, (3) there must not be more outgoing references of type R from
s than the upper multiplicity of R, (4) for containment references, it must not
create (4.1) loops in the containment hierarchy or (4.2) multiple parents, and
finally, (5) if R has an inverse reference it also have to satisfy (3) and (4).

```java
pattern mustReference_R(p, s, t) {
  find mustExist(p,s);
  find mustExist(t); S.R(s, t);
}

pattern mayReference_R(p, s, t) {
  /*1 */ find mayExist(p,s); find mayExist(p,t);
  /*2 */ find S(p,s); find T (p,t);
  /*3 */ count find mustReference_R(p, s, _) < {upper multiplicity of R});
  /*4.1*/ neg find mustContains(p,_,t);
  /*4.2*/ neg find mustTransitiveContains(p,t,s);
  /*5 */ {rules 3 and 4 for the inverse references}
} or {
  find mustReference_R(p, s, t);
}
```

# References
[1]  Famelis, M., Salay, R., Chechik, M.: Partial models: Towards modeling and reasoning with uncertainty. In: Proceedings of the 34th International Conference on Software Engineering. pp. 573–583. IEEE Press, Piscataway, NJ, USA (2012)