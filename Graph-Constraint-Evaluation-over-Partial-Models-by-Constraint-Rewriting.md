This page discusses the measurement for the paper "Graph Constraint Evaluation over
Partial Models by Constraint Rewriting".

# Target Metamodel
# Representation of MAVO uncertainty
In our approach, standard Ecore models are used to define
partial models enriched with special annotations on model elements which are
adapted from [1]. A simple metamodel for partial modeling is visible below. This partial model representation has three important characteristics:
(1) Reference elements represents the objects of the base model. (2) The uncer-
tainty annotations are added to the objects by may, set, variable references, and
to the partial model itself by the open attribute. (3) Finally, the new reference
helps gain more control over the open uncertainty: new contains prototypical
elements for each concrete (non-abstract) class of the metamodel that can be
instantiated if *open* is true.

# References
[1] Salay, R., Chechik, M., Famelis, M., Gorzny, J.: A methodology for verifying refinements of partial models. Journal of Object Technology 14(3), 3:1–31 (2015)