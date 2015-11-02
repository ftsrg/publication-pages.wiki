######_Tags:benchmarking EMF-IncQuery publication_

Model Driven Development systems exploit the benefit of instance model validation and model transformation. Ever-growing model sizes used for example in critical embedded systems development require more and more efficient tools. The most time consuming step during model validation or model transformation is the model query step. This benchmark aims to measure batch style query and incremental style query performance of existing EMF based tools. 

**Authors:** [Benedek Izsó](https://www.inf.mit.bme.hu/members/izso), [Zoltán Szatmári](https://www.inf.mit.bme.hu/members/szatmari), [István Ráth](https://www.inf.mit.bme.hu/members/rath), [Ákos Horváth](http://viatra.inf.mit.bme.hu/publications/trainbenchmark-scp), [Gábor Bergmann](https://www.inf.mit.bme.hu/en/members/bergmann) and [Dániel Varró](https://www.inf.mit.bme.hu/members/varro)
This benchmark page was created to supplement the article: [EMF-IncQuery: An Integrated Development Environment for Live Model Queries](https://github.com/FTSRG/publication-pages/wiki/A Demonstration of the EMF-IncQuery Development Environment)

For extended preliminary performance benchmark results see [this page](https://github.com/FTSRG/publication-pages/wiki/Efficient Instance-level Model Validation by Incremental Query Techniques - preliminary).


###Case Study Overview

The benchmark uses a domain-specific model of a railway system that contains most typical class diagram constructs. This metamodel will be instantiated, and concepts of the metamodel can be used in queries.


**Metamodel**

The metamodel is defined as an EMF metamodel:

![](https://github.com/FTSRG/publication-pages/wiki/Bechmarking/TrainMM.jpg)

A train _route_ can be defined by a set of _sensors_ between two neighboring _signals_. The state of a _signal_ can be _stop_ (when it is red), _go_ (when it is green) or _failure_. Sensors are associated with _track elements_, which can be a track _segment_ or a _switch_. The status of a switch can be _left_, _right_, _straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.


**Constraints**

Several high-level requirements can be specified that must hold for any valid instance models of a train system. The queries of the following constraints must return constraint _violating_ elements.


**Requirement 1**

<table border="1" cellpadding="1" cellspacing="1" style="height:445px; width:832px">
<tbody>
<tr>
<td>Name</td>
<td>SwitchSensor</td>
</tr>
<tr>
<td>Textual description</td>
<td>Every switch must have at least one sensor connected to it.</td>
</tr>
<tr>
<td>Graphical graph pattern</td>
<td><img alt="" src="/https://github.com/FTSRG/publication-pages/wiki/Benchmarking/OD_SwitchSensor.png" style="height:171px; width:181px"></td>
</tr>
<tr>
<td>Graph pattern</td>
<td>
<p>pattern switchSensor(Individual) = {<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Switch(Individual);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; neg find hasSensor(Individual);<br>
			}</p>
<p>			pattern hasSensor(Trackelement) = {<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Trackelement(Trackelement);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Sensor(Target);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Trackelement.TrackElement_sensor(Trackelement, Target);<br>
			}</p>
</td>
</tr>
<tr>
<td>OCL query</td>
<td>
<p>context Switch:<br>
			oclIsKindOf(Switch) and self.TrackElement_sensor-&gt;isEmpty()</p>
</td>
</tr>
</tbody>
</table>

**Requirement 2**



**Requirement 3**



**Requirement 4**




**Instance model generation**

The model generator instantiates the metamodel and generates EMF instance models, with size ranging from a few thousand elements (nodes and edges) up to approx. 14*109. The generator randomly introduced faulty element configurations into the model (with low percent). The distribution of nodes belonging to a type and outgoing degree of typed edges are depicted in the following diagram:



###Benchmark description

The benchmark simulates a typical model validation scenario in a model-driven system development process where small and local modifications are applied to large models (i.e. the knowledge base changes), and well-formedness constraints are continuously re-evaluated to check the correctness of the result model and highlight design flaws for engineers. A benchmark scenario is built up from well defined phases.


**Phases:**

* **Read:** In the first phase, the previously generated instance model is loaded from hard drive to memory. This includes parsing of the input, as well as initializing data structures of the tool. The latter can consume minimal time for a tool that performs only local search, but for incremental tools indexes or in-memory caches are initialized.
* **Check, re-check:** In the check phases the instance model is queried for invalid elements. This can be as simple as reading the results from cache, or the model can be traversed based on some index. Theoretically, cache or index building can be deferred from the read phase to the check phase, but it depends on the actual tool implementation. To the end of this phase, erroneous objects must be available in a list.
* **Modify:** In the first part of this phase, elements to be modified are selected. This is not measured, since it involves tool-dependent queries, and query performance is measured in the check phase in a more systematic way. The time of the second part is recorded, which consists only of instance model _**edit operations**_, like modifying objects, or deleting relations.

During the benchmark, the time of each phase is measured using nanotime precision which does not mean nanotime accuracy, this is why the highest resolution is 1 ms in the presented diagrams.


**Scenario:**

In the scenario defined by the benchmark a developer is assumed to sit in front of a model editor. The user first reads the model from file. Next a check is performed, reporting low number of constraint violating elements (0.06% of model elements for the RouteSensor case), so it can be understood and resolved by a human using the editor. During the modification the user always performs 100 random edits (fixed low constant) which increases the number of erroneous elements. These edits modifies only some elements of the model, and does not add or remove modules containing multiple instance model elements. Every edit is immediatelly followed by a re-check.


###Technical details

**Measurement environment**

The exact versions of the used software tools and parameters of the measurement hardware are shown in the following list.
* Measured tools
  * [EMF-IncQuery](http://www.eclipse.org/incquery/) 0.7.1.20130704131
  * [Eclipse OCL ](http://www.eclipse.org/modeling/mdt/?project=ocl)3.3.0.v20130610-1317
  * [OCL Impact Analysis](http://help.eclipse.org/indigo/index.jsp?topic=%2Forg.eclipse.ocl.doc%2Fhelp%2FImpactAnalyzer.html) 3.2.100.v20130520-1527
* Environment
  * [Eclipse: Kepler](http://www.eclipse.org/)
  * Java version 1.6
  * [Ubuntu](http://www.ubuntu.com/) precise 64 bit
* Hardware
  * CPU: Intel(R) Xeon(R) CPU L5420 @2.50 GHz
  * 32 GB RAM

**Measurement procedure**

The benchmark procedure is implemented as Java applications (or Eclipse Application where necessary). The binaries are independent (i.e.: jar-s are not included which are not dependencies), and the tests are executed in different JVMs in a fully automated way.

To reproduce our measurement please follow these steps:

1. Setup the 64 bit Linux environment with Java and Eclipse Kepler
2. Checkout the metamodel project into an Eclipse workspace from SVN:
  * [hu.bme.mit.Train](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train/)
3. In a runtime Eclipse (where the metamodel plug-in is loaded) checkout the benchmark projects from SVN:
  * [hu.bme.mit.Train.common](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train.common/)
  * [hu.bme.mit.Train.constraintCheck](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train.constraintCheck/)
  * hu.bme.mit.Train.constraintCheck.eoclia
  * [hu.bme.mit.Train.constraintCheck.incQuery.0.6](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train.constraintCheck.eoclia/)
  * [hu.bme.mit.Train.constraintCheck.incQuery.0.6.patterns](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train.constraintCheck.incQuery.0.6.patterns/)
  * [hu.bme.mit.Train.constraintCheck.mdtocl](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/trainBenchmark-4q/hu.bme.mit.Train.constraintCheck.mdtocl/)
4. Checkout the instance model project holder from SVN:
  * [hu.bme.mit.Train.InstanceModels](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/models/trainBenchmark/hu.bme.mit.Train.InstanceModels/)
5. In the RuntimeConstants.java file of the hu.bme.mit.Train.common project set workspacePath to point to the workspace containing the hu.bme.mit.Train.InstanceModel project.
6. Instance models can be generated automatically with the [generator](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.generator/), but it is easier (and recommended) to simply download the [previously generated EMFinstance models](http://trainbenchmark.inf.mit.bme.hu/models_concept.zip). After unzipping, there must be a file named e.g.: hu.bme.mit.Train.InstanceModels/models/testBig_XForm_1.concept.
7. Testcases must be exported to runnable JAR files (Eclipse OCL and the Impact Analyser) or as Eclipse products (for EMF-IncQuery).
8. The whole benchmark can be run utomatically with the help of scripts in [hu.bme.mit.Train.tests.nativ](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.tests.nativ/) . (scripts/runTestsSep.sh for the runnable JARs and runTestsSep.Prod.sh for Eclipse Applications.)


###Measurement results

As the exact tasks done by a tool (independently from the actual API calls) can happen in one phase or in another, two wall clock times were measured, which hopefully results in a more fair comparison:
* **Batch validation:** is the sum of the read and first check phase.
* **Incremental validation:** is the sum of all edits and re-checks (checks excluding the first one).
* **Memory usage:** heap memory usage measured at the end of the execution.

The raw results can be downloaded here, while the diagrams are presented below.


###Batch validation

**SwitchSensor**

**PosLength**

**RouteSensor**

**SignalNeighbor**

**On-the-fly revalidation**

**SwitchSensor**

**PosLength**

**RouteSensor**

**SignalNeighbor**

**Memory overhead**

**SwitchSensor**

**PosLength**

**RouteSensor**

**SignalNeighbor**


