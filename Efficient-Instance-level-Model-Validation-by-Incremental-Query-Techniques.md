# Efficient Instance-level Model Validation by Incremental Query Techniques

## Publication Reference
**Towards precise metrics for predicting graph query performance**  
*Benedek Izsó, Zoltán Szatmári, Gábor Bergmann, Ákos Horváth, István Ráth*  
IEEE/ACM 28th International Conference on Automated Software Engineering (ASE), Pages 412–431, 2013  
DOI: [10.1109/ASE.2013.6693100](https://doi.org/10.1109/ASE.2013.6693100)

## Abstract
Model Driven Development systems exploit the benefit of instance model validation and model transformation. Ever-growing model sizes used for example in critical embedded systems development require more and more efficient tools. The most time consuming step during model validation or model transformation is the model query step. This benchmark aims to measure batch style query and incremental style query of existing OWL (or RDF) and EMF based tools.

## Tags
benchmarking, EMF-IncQuery, model validation, incremental queries, graph query performance, train benchmark

## Authors
[Benedek Izsó](https://www.inf.mit.bme.hu/members/izso), [Zoltán Szatmári](https://www.inf.mit.bme.hu/members/szatmari), [István Ráth](https://www.inf.mit.bme.hu/members/rath), [Ákos Horváth](http://mit.bme.hu/~ahorvath), [Gábor Bergmann](http://mit.bme.hu/~bergmann/en), [Balázs Polgár](https://www.inf.mit.bme.hu/members/polgar), [Gergely Varró](http://www.es.tu-darmstadt.de/mitarbeiter/gergely-varro/) and [Dániel Varró](https://www.inf.mit.bme.hu/members/varro)


### Case Study Overview

Our experimental validation uses a domain-specific model of a railway system to demonstrate that instance-level ontology validation can be carried out orders of magnitude faster along this mapping compared to ontology reasoner tools. We demonstrate our approach using an example from the railway domain. The domain metamodel originates from the MOGENTES EU FP7 project, and the requirements were defined by railway domain experts.
 
#### Metamodel

The metamodel is defined in EMF language:

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/TrainMM.jpg)

A train _route_ can be defined by a set of _sensors_ between two neighboring _signals_. The state of a _signal_ can be _stop_ (when it is red), _go_ (when it is green) or _failure_. Sensors are associated with track _elements_, which can be a track segment or a _switch_. The status of a switch can be _left_, _right_, _straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.
 
#### Constraints

Several high-level requirements can be specified that must hold for any valid instance models of a train system. The queries of the following constraints must return constraint _violating_ elements.


##### Requirement 1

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
<td><img alt="" src="https://github.com/FTSRG/publication-pages/wiki/Efficient/OD_SwitchSensor.png" style="height:171px; width:181px"></td>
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

##### Requirement 2

<table border="1" cellpadding="1" cellspacing="1" style="height:245px; width:834px">
<tbody>
<tr>
<td>Name</td>
<td>PosLength</td>
</tr>
<tr>
<td>Textual description</td>
<td>A segment must have positive length.</td>
</tr>
<tr>
<td>Graphical graph pattern</td>
<td><img alt="" src="https://github.com/FTSRG/publication-pages/wiki/Efficient/OD_PosLength.jpg" style="height:65px; width:179px"></td>
</tr>
<tr>
<td>Graph Pattern</td>
<td>pattern posLength(Source, Target) = {<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Segment(Source);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Segment.Segment_length(Source, Target);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; check((Target as Integer) &lt;= 0);<br>
			}</td>
</tr>
<tr>
<td>OCL query</td>
<td>
<p>context Segment:<br>
			oclIsKindOf(Segment) and Segment_length &lt;= 0</p>
</td>
</tr>
</tbody>
</table>

##### Requirement 3

<table border="1" cellpadding="1" cellspacing="1" style="height:505px; width:835px">
<tbody>
<tr>
<td>Name</td>
<td>RouteSensor</td>
</tr>
<tr>
<td>Textual description</td>
<td>All sensors that are associated with a switch that belongs to a route must also be associated directly with the same route.</td>
</tr>
<tr>
<td>Graphical graph pattern</td>
<td><img alt="" src="https://github.com/FTSRG/publication-pages/wiki/Efficient/OD_RouteSensor.png" style="height:129px; width:626px"></td>
</tr>
<tr>
<td>Graph pattern</td>
<td>pattern routeSensor(Sen, Sw, Sp, R) = {<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Route(R);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; SwitchPosition(Sp);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Switch(Sw);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Sensor(Sen);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Route.Route_switchPosition(R, Sp);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; SwitchPosition.SwitchPosition_switch(Sp, Sw);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Trackelement.TrackElement_sensor(Sw, Sen);<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; &nbsp;<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; neg find head(Sen, R); &nbsp;<br>
			}
<p>			pattern head(Sen, R) = {<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Route.Route_routeDefinition(R, Sen);<br>
			}</p></td>
</tr>
<tr>
<td>OCL query</td>
<td>
<p>context Sensor:<br>
			oclIsKindOf(Sensor) and not self.Sensor_trackElement-&gt;forAll(te|<br>
			&nbsp;&nbsp; te.oclIsKindOf(Switch) implies te.oclAsType(Switch).Switch_switchPosition-&gt;forAll(sp|<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; sp.SwitchPosition_route.Route_routeDefinition-&gt;includes(self)))</p>
</td>
</tr>
</tbody>
</table>

##### Requirement 4

<table border="1" cellpadding="1" cellspacing="1" style="height:111px; width:835px">
<tbody>
<tr>
<td style="width:96px">Name</td>
<td style="width:756px">SignalNeighbor</td>
</tr>
<tr>
<td style="width:96px">Textual description</td>
<td style="width:756px">A route is incorrect, if it has a signal, and a sensor connected to another sensor by two track element, but there is no other route that connects the same signal and the other sensor. This pattern checks for the absence of cycles, so the efficiency of join is tested. One-way navigable references are also present in the constraint, so the efficient evaluation of these are also tested.</td>
</tr>
<tr>
<td style="width:96px">Graphical graph pattern</td>
<td style="width:756px"><img alt="" src="https://github.com/FTSRG/publication-pages/wiki/Efficient/OD_SignalNeighbor.png" style="height:296px; width:643px"></td>
</tr>
<tr>
<td style="width:96px">Graph pattern</td>
<td style="width:756px">pattern signalNeighbor(R1) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;find exitSignalSensor(SigA, R1, Sen1A);<br>
			&nbsp;&nbsp; &nbsp;find connectingSensors(Sen1A, Sen2A);<br>
			&nbsp;&nbsp; &nbsp;find rDefinition(R3A, Sen2A);<br>
			&nbsp;&nbsp; &nbsp;R3A != R1;<br>
			&nbsp;&nbsp; &nbsp;neg find entrySignalSensor(SigA, _R2A, Sen2A);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern exitSignalSensor(Sig, R1, Sen1) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;find exitSignal(R1, Sig);<br>
			&nbsp;&nbsp; &nbsp;find rDefinition(R1, Sen1);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern entrySignalSensor(Sig, R2, Sen2) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;find entrySignal(R2, Sig);<br>
			&nbsp;&nbsp; &nbsp;find rDefinition(R2, Sen2);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern entrySignal(R, Sig) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;Route(R);<br>
			&nbsp;&nbsp; &nbsp;Signal(Sig);<br>
			&nbsp;&nbsp; &nbsp;Route.Route_entry(R, Sig);<br>
			}
<p>			pattern exitSignal(R, Sig) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;Route(R);<br>
			&nbsp;&nbsp; &nbsp;Signal(Sig);<br>
			&nbsp;&nbsp; &nbsp;Route.Route_exit(R, Sig);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern rDefinition(R, Sen) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;Route(R);<br>
			&nbsp;&nbsp; &nbsp;Sensor(Sen);<br>
			&nbsp;&nbsp; &nbsp;Route.Route_routeDefinition(R, Sen);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern connectingSensors(Sen1, Sen2) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;find sensorTrackelement(Sen1, Te1);<br>
			&nbsp;&nbsp; &nbsp;find sensorTrackelement(Sen2, Te2);<br>
			&nbsp;&nbsp; &nbsp;find trackelementConnected(Te1, Te2);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern trackelementConnected(Te1, Te2) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;Trackelement(Te1);<br>
			&nbsp;&nbsp; &nbsp;Trackelement(Te2);<br>
			&nbsp;&nbsp; &nbsp;Trackelement.TrackElement_connectsTo(Te1, Te2);<br>
			}<br>
			&nbsp;&nbsp; &nbsp;<br>
			&nbsp;&nbsp; &nbsp;<br>
			pattern sensorTrackelement(Sen, Te) =<br>
			{<br>
			&nbsp;&nbsp; &nbsp;Sensor(Sen);<br>
			&nbsp;&nbsp; &nbsp;Trackelement(Te);<br>
			&nbsp;&nbsp; &nbsp;Sensor.Sensor_trackElement(Sen, Te);<br>
			}</p></td>
</tr>
<tr>
<td style="width:96px">OCL query</td>
<td style="width:756px">context Route:<br>
			oclIsKindOf(Route) and self.Route_exit-&gt;exists(signal |<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; self.Route_routeDefinition.Sensor_trackElement.TrackElement_connectsTo.TrackElement_sensor-&gt;exists(sen2 |<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Route.allInstances()-&gt;exists(route2X |<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; (route2X &lt;&gt; self) and route2X.Route_routeDefinition-&gt;includes(sen2)<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; )<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; and not (<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; Route.allInstances()-&gt;exists(route2 |<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; route2.Route_routeDefinition-&gt;includes(sen2) and route2.Route_entry = signal<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; )<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; )<br>
			&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; )<br>
			)</td>
</tr>
</tbody>
</table>

##### Instance model generation

The model generator instantiates the metamodel and generates EMF instance models, with size ranging from a few thousand elements (nodes and edges) up to approx. 14*109. The generator randomly introduced faulty element configurations into the model (with low percentage). The distribution of nodes belonging to a type and outgoing degree of typed edges are depicted in the following diagram:

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/instanceCharacteristic8.png)

### Benchmark description

The benchmark simulates a typical model validation scenario in a model-driven system development process where small and local modifications are applied to large models (i.e. the knowledge base changes), and well-formedness constraints are continuously re-evaluated to check the correctness of the result model and highlight design flaws for engineers. A benchmark scenario is built up from well defined phases.


#### Phases

* **Read**: In the first phase, the previously generated instance model is loaded from hard drive to memory. This includes parsing of the input, as well as initializing data structures of the tool. The latter can consume minimal time for a tool that performs only local search, but for incremental tools indexes or in-memory caches are initialized.
* **Check, re-check**: In the check phases the instance model is queried for invalid elements. This can be as simple as reading the results from cache, or the model can be traversed based on some index. Theoretically, cache or index building can be deferred from the read phase to the check phase, but it depends on the actual tool implementation. To the end of this phase, erroneous objects must be available in a list.
* **Modify**: In the first part of this phase, elements to be modified are selected. This is not measured, since it involves tool-dependent queries, and query performance is measured in the check phase in a more systematic way. The time of the second part is recorded, which consists only of instance model edit operations, like modifying objects, or deleting relations.

During the benchmark, the time of each phase is measured using nanotime precision (which does not mean nanotime accuracy). This is why the highest resolution is 1 ms in the presented diagrams.

### Technical details

#### Measurement environment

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

#### Sources

Metamodels, tool specific benchmark codes and helping Linux scripts are available for download from SVN.


### Measurement results

Benchmark diagrams can be downloaded from here. The following four diagram types are defined:
* **Batch validation**: is the sum of the read and first check phase
* **Incremental validation**: is the median of 100*(1*edit+1*re-check)
* **Batch Transformation**: is the total time of all phases (read+first check+10*edit+re-check)
* **Memory usage**: heap memory usage measured at the end of the execution

#### Batch validation

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchValid_SignalNeighbor.png)

#### Incremental validation

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_IncQuery_SignalNeighbor.png)


#### Batch transformation

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_BatchTrafo_SignalNeighbor.png)


#### Memory usage

**SwitchSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_SwitchSensor.png)

**PosLength query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_PosLength.png)

**RouteSensor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_RouteSensor.png)

**SignalNeighbor query**

![](https://github.com/FTSRG/publication-pages/wiki/Efficient/trainBenchmark_Memory_User_SignalNeighbor.png)