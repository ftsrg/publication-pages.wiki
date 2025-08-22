# Visualization of Traceability Models

## Publication Reference

**Title:** [Visualization of Traceability Models with Domain-specific Layouting](https://www.academia.edu/14501117/Visualization_of_Traceability_Models_with_Domain_specific_Layouting)  
**Authors:** Ábel Hegedűs, Zoltán Ujhelyi, Ákos Horváth, István Ráth  
**Workshop:** GraBaTs 2010 - Graph-Based Tools  
**Year:** 2010  
**Context:** International Conference on Graph Transformation (ICGT 2010)  
**Published in:** Electronic Notes in Theoretical Computer Science, Elsevier

## Abstract

This paper introduces a method for creating a usable graphical representation for traceability models using domain-specific layout algorithms. The approach addresses the need for effective visualization of traceability relationships in model-driven engineering contexts, particularly focusing on the visualization of traceability models generated during model transformations. The work demonstrates the application of domain-specific layouting techniques using BPEL-to-SAL transformation and Ecore-to-Genmodel transformation case studies.

**Authors**: Ábel Hegedüs, Zoltán Ujhelyi, Ákos Horváth, István Ráth

In the GraBaTs 2010 article Visualization of Traceability Models with Domain-specific Layouting1 we introduced a method for creating a usable graphical representation for traceability models. In the paper we used a verification transformation as a case study, and detailed the possibilities of creating a visualization of the traceability models of the transformation. This webpage displays the results of the visualization.

The core visualization component can be downloaded from the Viatra2 update site, and additional features for visualization presets of the BPEL and Ecore examples are available as well.

 
## Case Study: Traceability Models of a Transformation

In the paper we described a transformation of BPEL models to the SAL model checker tool for model verification. The traceability models of this transformation are used to back-annotate the results of the model checker to the original BPEL model to provide feedback for the BPEL developer.
As demonstration of our visualization result we use two BPEL models as a source model: a very simple workflow model with a single node, and the credit process BPEL case study defined in the Sensoria project2. The traceability models were created in the Viatra23 model transformation framework, and the same framework has been extended to create a visual representation of this model.


## The Traceability Models of the Simple BPEL Workflow

Our simple workflow is the description of a format checker: first it receives an element in Rec1, decides whether if its correct, and if it is, it executes the fill output task, otherwise the transform task, then sends back the reply.

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/bpel_process_simple.png)

A simple layout algorithm.

To illustrate the need for the domain-specific layout algorithm, the first two images display the traceability models visualized using generic layout algorithms. The first uses a radial algorithm, that displays the nodes in concentric circles. This way the inner circle consists of the reference model. It is important to note, that the outer circle constains the elements of the source and target models mixed.

When using a generic, three-column grid as a layout algorithm, the result is not usable at all, as arcs are crossing each other, and the nodes as well, which harms the understandability of the graph. When using the same layout with a domain-specific ordering (as described in the paper), the result is much better: in the first part of the graph the result is as expected - three columns for the three parts of the model. But the end of the graph nodes get misplaced as the Process object is connected to more reference elements.

This issue can be fixed by replacing the column-selector part of the layout algorithm with a check of the element type: source elements get in the first column, target elements to the third column and reference elements to the middle one. This way the resulting graph looks better.


![](https://github.com/FTSRG/publication-pages/wiki/Visualization/process_simple_radial.png)

Radial layout - Simple BPEL model

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/process_simple_grid.png)
 
Generic grid layout - Simple BPEL model
 
![](https://github.com/FTSRG/publication-pages/wiki/Visualization/process_simple_ordered.png)

Ordered grid layout - Simple BPEL model

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/process_simple_dsl.png)

Domain-specific layout - Simple BPEL model



## The Traceability Models of the Credit Process BPEL Workflow

The credit process workflow from the Sensoria project describes a credit request process in BPEL. We used this process as a running example for generating the traceability model, and then visualizing it.


![](https://github.com/FTSRG/publication-pages/wiki/Visualization/creditprocess_bpel.png)

Credit process - Overview
 
![](https://github.com/FTSRG/publication-pages/wiki/Visualization/creditprocess_bpel_sub1.png)

Credit process - Part 1/3

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/creditprocess_bpel_sub2.png)

Credit process - Part 2/3
 
![](https://github.com/FTSRG/publication-pages/wiki/Visualization/creditprocess_bpel_sub3.png)

Credit process - Part 3/3


When using the radial layout on the larger BPEL model, opposed to the somewhat usable model of the simple workflow it becomes hardly usable at all, as the nodes are overlapping, and we get two concentric circle of nodes. On the other hand our domain-specific layout scales much better: although the resulting graph needs more space then available on a typical display, it only needs vertical scrolling, and remains clear-cut.


![](https://github.com/FTSRG/publication-pages/wiki/Visualization/refmodel_radial.png)
 
Radial layout - Credit Process

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/refmodel_dsl.png)

Domain-specific layout - Credit Process (part 1/2)

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/refmodel_dsl2.png)

Domain-specific layout - Credit Process (part 2/2)


## Case Study: Ecore2Genmodel Transformation

We evaluated our layout algorithm using the Ecore to Genmodel case study of the Transformation Tool Contest 2010. The Ecore models are the metamodels of the EMF modeling framework, and Genmodels are used to generate classes from a referenced metamodel.

The case study asked for transformations, that could generate Genmodels from Ecore models. In this case static traceability was different, as the Genmodels contained direct references to the Ecore model, no dedicated traceability model was created.

A very similar solution can be used for the visualization of the traceability model in this case as in the the previous one, except only two columns are used for the source and target models. If the three-column layout is required, the connecting relations can be showed as nodes instead of arcs (as seen in the third image).


![](https://github.com/FTSRG/publication-pages/wiki/Visualization/school_ecore.png)
 
The Ecore diagram of the Source model

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/ecore2genmodel.png)

Visualization of the Ecore to Genmodel traceability model

![](https://github.com/FTSRG/publication-pages/wiki/Visualization/ecore-arcs.png)

Visualization of the Ecore to Genmodel traceability model with relations as nodes


## Video Demonstration

**Overview video**

This video shows the basic concepts of our solution. The layout algorithm has been updated a bit since the recording, but the basic conceptions still hold.

https://www.youtube.com/watch?feature=player_embedded&v=-14NafPduiY


**Change Handling**

This video illustrates how the proposed layout algorithm reacts to changes in the model space.

https://www.youtube.com/watch?feature=player_embedded&v=RR2SenFt2ag

## Footnotes

1. This work was partially supported by the <a href="http://www.securechange.eu/" target="_blank">SecureChange European project (ICT-FET-231101)</a> and the CERTIMOT project.
2. Sensoria project: D8.3.a: <a href="http://www.pst.informatik.uni-muenchen.de/projekte/Sensoria/del_24/D8.3.a.pdf" target="_blank">Requirements modeling and analysis of selected scenarios Finance Case Study</a>
3. <a href="http://www.eclipse.org/viatra/" target="_blank">Viatra2</a> Model Transformation Framework

---

**Tags:** traceability-models, visualization, domain-specific-layouting, model-transformations, viatra2, bpel, sal, ecore, genmodel, graph-layout, grabats, publication