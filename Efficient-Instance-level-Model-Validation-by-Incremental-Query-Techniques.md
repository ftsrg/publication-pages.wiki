######_Tags:benchmarking EMF-IncQuery_

Model Driven Development systems exploit the benefit of instance model validation and model transformation. Ever-growing model sizes used for example in critical embedded systems development require more and more efficient tools. The most time consuming step during model validation or model transformation is the model query step. This benchmark aims to measure batch style query and incremental style query of existing OWL (or RDF) and EMF based tools.
 
**Authors**: [Benedek Izsó](https://www.inf.mit.bme.hu/members/izso), [Zoltán Szatmári](https://www.inf.mit.bme.hu/members/szatmari), [István Ráth](https://www.inf.mit.bme.hu/members/rath), [Ákos Horváth](http://mit.bme.hu/~ahorvath), [Gábor Bergmann](http://mit.bme.hu/~bergmann/en), [Balázs Polgár](https://www.inf.mit.bme.hu/members/polgar), [Gergely Varró](http://www.es.tu-darmstadt.de/mitarbeiter/gergely-varro/) and [Dániel Varró](https://www.inf.mit.bme.hu/members/varro)


###Case Study Overview

Our experimental validation uses a domain-specific model of a railway system to demonstrate that instance-level ontology validation can be carried out orders of magnitude faster along this mapping compared to ontology reasoner tools. We demonstrate our approach using an example from the railway domain. The domain metamodel originates from the MOGENTES EU FP7 project, and the requirements were defined by railway domain experts.
 
####Metamodel

The metamodel is defined in EMF language:

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/TrainMM.jpg)

A train _route_ can be defined by a set of _sensors_ between two neighboring _signals_. The state of a _signal_ can be _stop_ (when it is red), _go_ (when it is green) or _failure_. Sensors are associated with track _elements_, which can be a track segment or a _switch_. The status of a switch can be _left_, _right_, _straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.
 
####Constraints

Several high-level requirements can be specified that must hold for any valid instance models of a train system. The queries of the following constraints must return constraint _violating_ elements.


#####Requirement 1



#####Requirement 2

#####Requirement 3

#####Requirement 4

#####Instance model generation

The model generator instantiates the metamodel and generates EMF instance models, with size ranging from a few thousand elements (nodes and edges) up to approx. 14*109. The generator randomly introduced faulty element configurations into the model (with low percentage). The distribution of nodes belonging to a type and outgoing degree of typed edges are depicted in the following diagram:

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/instanceCharacteristic8.png)

###Benchmark description

The benchmark simulates a typical model validation scenario in a model-driven system development process where small and local modifications are applied to large models (i.e. the knowledge base changes), and well-formedness constraints are continuously re-evaluated to check the correctness of the result model and highlight design flaws for engineers. A benchmark scenario is built up from well defined phases.


####Phases:

* **Read**: In the first phase, the previously generated instance model is loaded from hard drive to memory. This includes parsing of the input, as well as initializing data structures of the tool. The latter can consume minimal time for a tool that performs only local search, but for incremental tools indexes or in-memory caches are initialized.
* **Check, re-check**: In the check phases the instance model is queried for invalid elements. This can be as simple as reading the results from cache, or the model can be traversed based on some index. Theoretically, cache or index building can be deferred from the read phase to the check phase, but it depends on the actual tool implementation. To the end of this phase, erroneous objects must be available in a list.
* **Modify**: In the first part of this phase, elements to be modified are selected. This is not measured, since it involves tool-dependent queries, and query performance is measured in the check phase in a more systematic way. The time of the second part is recorded, which consists only of instance model edit operations, like modifying objects, or deleting relations.

During the benchmark, the time of each phase is measured using nanotime precision (which does not mean nanotime accuracy). This is why the highest resolution is 1 ms in the presented diagrams.

###Technical details

####Measurement environment

The exact versions of the used software tools and parameters of the measurement hardware are shown in the following list.

* Measured tools
  * [Java](http://www.oracle.com/technetwork/java/javase/downloads/index.html)
  * [EMF-IncQuery](http://eclipse.org/incquery) 0.7.1.20130704131
  * [Eclipse OCL](http://www.eclipse.org/modeling/mdt/?project=ocl) 3.3.0.v20130610-1317
  * [Eclipse OCL CG](http://www.eclipse.org/modeling/mdt/?project=ocl) (Code Generation)
  * [OCL Impact Analysis](http://help.eclipse.org/indigo/index.jsp?topic=%2Forg.eclipse.ocl.doc%2Fhelp%2FImpactAnalyzer.html) 3.2.100.v20130520-1527 (combined with Eclipse OCL for the batch mode)
  * [4store](http://4store.org/)
  * [Drools](http://www.jboss.org/drools) 5.2.0
  * Praxis
  * [Pellet](http://clarkparsia.com/pellet) 2.1.1
  * [Sesame](http://www.openrdf.org/) 2.5.0
  * [Jena](http://openjena.org/TDB/) 2.6.4
  * [OpenVirtuoso](http://www.openlinksw.com/dataspace/dav/wiki/Main/VOSIndex) 6.1.3
  * [Stardog](http://stardog.com/) 0.9.2.1
  * [Allegro Graph](http://www.franz.com/agraph/allegrograph/) 4.5
  * ModelAnalyzer of Egyed
  * [Neo4j](http://www.neo4j.org/)
  * [MySQL](http://www.mysql.com/)
  *([RacerPro](http://www.racer-systems.com/) Version 2.0 2011-07-11)
* Environment
  * [Eclipse: Kepler](http://www.eclipse.org/)
  * Java version 1.6
  * [Ubuntu](http://www.ubuntu.com/) precise 64 bit
* Hardware
  * CPU: Intel(R) Xeon(R) CPU L5420 @2.50 GHz
  * 32 GB RAM

####Sources:

Metamodels, tool specific benchmark codes and helping Linux scripts are available for download from SVN.


###Measurement results

Benchmark diagrams can be downloaded from here. The following four diagram types are defined:
* **Batch validation**: is the sum of the read and first check phase
* **Incremental validation**: is the median of 100*(1*edit+1*re-check)
* **Batch Transformation**: is the total time of all phases (read+first check+10*edit+re-check)
* **Memory usage**: heap memory usage measured at the end of the execution

####Batch validation

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_SignalNeighbor.png)

####Incremental validation

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_SignalNeighbor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_SignalNeighbor.png)


**Batch transformation**

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_SignalNeighbor.png)


**Memory usage**

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_SignalNeighbor.png)