# Graph patterns from OCL: a performance evaluation

**Publication**: Bergmann, G. (2014). [Translating OCL to Graph Patterns](https://link.springer.com/chapter/10.1007/978-3-319-11653-2_41). In: Dingel, J., Schulte, W., Ramos, I., Abrahão, S., Insfran, E. (eds) *Model-Driven Engineering Languages and Systems*. MODELS 2014. Lecture Notes in Computer Science, vol 8767. Springer, Cham. doi:10.1007/978-3-319-11653-2_41

**Abstract**: This paper presents an automated mapping (OCL2IQ) that transforms a large sublanguage of OCL expressions to equivalent graph patterns in the dialect of EMF-IncQuery. The work demonstrates that efficient, incremental query evaluation can be delivered for OCL expressions by transforming them to graph patterns of equivalent semantics. Performance measurements using the Train Benchmark show that automatically generated graph patterns perform similarly to manually written EMF-IncQuery code, outperforming pure Java as well as stateless or incremental OCL-based approaches.

**Tags**: `OCL` `graph-patterns` `EMF-IncQuery` `performance-evaluation` `model-queries` `Train-Benchmark` `query-optimization` `publication`

Model-driven tools use model queries for many purposes, including validation of well-formedness rules and specification of derived features. The majority of declarative model query corpus available in industry appears to use the OCL language. Graph pattern based queries, however, would have a number of advantages due to their more abstract specification, such as performance improvements through advanced query evaluation techniques. As query performance can be a key issue with large models, evaluating graph patterns instead of OCL queries could be useful in practice. The measurements presented here give justification to automatically mapping OCL to equivalent graph patterns by showing that one can deliver efficient, incremental query evaluation for a subset of OCL expressions.

**Author:** [Gábor Bergmann](https://www.inf.mit.bme.hu/en/members/bergmann)

This benchmark page was created to supplement the article: [Translating OCL to Graph Patterns](https://inf.mit.bme.hu/research/publications/translating-ocl-graph-patterns), accepted into the programme of MODELS'14.


## Overview of the approach

Since the majority of declarative model query corpus available in industry appears to be OCL, the above mentioned benefits can only be reaped by translating OCL queries into graph patterns. This is not always possible, as OCL is more expressive. Nevertheless, by  extending prior work, an automated mapping **OCL2IQ** is presented in the paper that transforms a large sublanguage of OCL expressions to equivalent graph patterns in the dialect of [EMF-IncQuery](http://www.eclipse.org/incquery/).

The justification of the proposed mapping is that one can deliver efficient, incremental query evaluation for a subset of OCL expressions by transforming them to graph patterns of equivalent semantics, and applying EMF-IncQuery. To demonstrate this, a subset of an existing performance benchmark for well-formedness (invariant) constraint checking was applied.

The [Train Benchmark](http://incquery.net/publications/trainbenchmark-scp) defines a number of well-formedness constraints (of which only **SignalNeighbor** is used here) in a custom metamodel, and measures the constraint checking performance of various model query tools as they process automatically generated instance models of various sizes conforming to the metamodel. The goal is to provide near instantaneous feedback on constraint violations as the (simulated) user is editing a large model. The workload and measured performance indicators involve: (phase 1) reading the model, (phase 2) checking it for any inconsistencies as defined by the well-formedness constraint, (phase 3) simulating a transformation / manual editing of the model that performs a predefined sequence of modifications, and (phase 4) checking the updated model as well for inconsistencies. For fair comparison of stateless tools against incremental ones, the most relevant performance indicators are phase 1+2 ("Batch Validation") execution time and phase 3+4 ("Continuous Validation") execution time (and of course the memory footprint).


## Translating OCL to Graph Patterns

The procedure of mapping OCL expressions to graph patterns has been presented in the MODELS'14 paper [Translating OCL to Graph Patterns](https://inf.mit.bme.hu/research/publications/translating-ocl-graph-patterns). Due to restrictions on paper length, not all OCL elements could be discussed in the paper; complete treatment of the OCL Standard Library is available in this extended on-line version:

* [Gábor Bergmann: Translating OCL to Graph Patterns - EXTENDED VERSION](https://github.com/FTSRG/publication-pages/wiki/Graph/models2014-ocl2iq-extended-version1.pdf)
  * Extended version of the MODELS 2014 paper, containing an appendix with complete coverage of the built-in OCL operations (OCL Standard Library) defined in the [OMG OCL Standard 2.4.](http://www.omg.org/spec/OCL/2.4/)


## Case study

The following case study description reuses content [from this Train Benchmark site](http://incquery.net/publications/trainbenchmark-scp).
The benchmark uses a domain-specific model of a railway system that contains most typical class diagram constructs. This metamodel will be instantiated, and concepts of the metamodel can be used in queries.


### Metamodel

The metamodel is defined as an EMF metamodel:

![](https://github.com/FTSRG/publication-pages/wiki/Graph/TrainMM.jpg)

A train _route_ can be defined by a set of _sensors_ between two neighboring _signals_. The state of a _signal_ can be _stop_ (when it is red), go (when it is green) or _failure_. Sensors are associated with _track elements_, which can be a track _segment_ or a _switch_. The status of a switch can be _left_, _right_, _straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.


### Constraints

Several high-level requirements can be specified that must hold for any valid instance models of a train system. The queries of  constraints return the set of constraint violating elements. The current benchmark evaluation is restricted in scope to **SignalNeighbor**, which is the most complex of Train Benchmark constraints.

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
<td style="width:756px"><img alt="" src="https://github.com/FTSRG/publication-pages/wiki/Graph/OD_SignalNeighbor.png" style="height:296px; width:643px"></td>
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

### Instance model generation

The model generator instantiates the metamodel and generates EMF instance models, with size ranging from a few thousand elements (nodes and edges) up to approx. 14*109. The generator randomly introduced faulty element configurations into the model (with low percent). The distribution of nodes belonging to a type and outgoing degree of typed edges are depicted in the following diagram:

![](https://github.com/FTSRG/publication-pages/wiki/Graph/instanceCharacteristic8.png)

The current measurements were restricted to four instance model sizes, with respectively 113K, 213K, 435K and 867K model elements. All tools were evaluated on at least two different model sizes, allowing for extrapolation of scalability.


## Benchmark description

The benchmark simulates a typical model validation scenario in a model-driven system development process where small and local modifications are applied to large models (i.e. the knowledge base changes), and well-formedness constraints are continuously re-evaluated to check the correctness of the result model and highlight design flaws for engineers. A benchmark scenario is built up from well defined phases.


### Phases

* **Phase 1 - Read:** In the first phase, the previously generated instance model is loaded from hard drive to memory. This includes parsing of the input, as well as initializing data structures of the tool. The latter can consume minimal time for a tool that performs only local search, but for incremental tools indexes or in-memory caches are initialized.
* **Phase 2/4 - Check/re-check:** In the check phases the instance model is queried for invalid elements. This can be as simple as reading the results from cache (in case of incremental techniques), or the model can be traversed based on some index. Theoretically, cache or index building can be deferred from the read phase to the check phase, but it depends on the actual tool implementation. At the end of this phase, erroneous objects must be available in a list.
* **Phase 3 - Modify:** In the first part of this phase, the elements that will be modified are selected. (This preparation is implemented independently of the query technology, and is thus not included in the measurements.). What is measured is the time of the second part, which consists only of edit operations on the preselected instance model elements, such as modifying attribute values, or deleting relations.

During the benchmark, the time of each phase is measured using nanotime precision which does not mean nanosecond accuracy, this is why the highest resolution is 1 ms in the presented diagrams.


## Model Manipulation Workload

The performance of incremental techniques may depend on what kind of change workload is performed in phase 3.

In the _UserScenario_, a developer is assumed to sit in front of a model editor. The user first _reads_ the model from file. Next a _check_ is performed, reporting low number of constraint violating elements (0.06% of model elements for the RouteSensor case), so it can be understood and resolved by a human using the editor. During the modification the user always performs 10 random _edits_ (fixed low constant) which increases the number of erroneous elements. These edits modifies only some elements of the model, and does not add or remove modules containing multiple instance model elements. In particular, every edit step (_phase 3_) sets the _entry_ reference of a randomly preselected _Route_ to null. The workflow actually executes _phase_ 3+4 a total of 10 times; the reported measurement values are the average time of one repetition (edit + 1 _re-check_).

The _ModelXFormScenario_, on the other hand, attempts to simulate a transformation that applies an automated (albeit trivial) fix to some detected constraint violations. In particular, the edit step (_phase 3_) sets the exit reference of 10 randomly preselected violating _Routes_ to null, thereby satisfying these instances of the constraint. The edit is immediatelly followed by the _re-check_.


### Tools

The run-time performance of the following solutions were compared:

* **Java** a naive Java implementation of the constraint check, as a hypothetical programmer would quickly implement it, without any special effort to improve performance.
* **EIQ** hand-written graph patterns evaluated incrementally by EMF-IncQuery.
* **OCL** the OCL interpreter of Eclipse, as it evaluates the OCL representation of the constraint check.
* **OCL-CG** is Java code generated from the same OCL expression by Eclipse OCL.
* **OCL-IA** the OCL Impact Analyzer toolkit of Eclipse OCL, as it incrementally evaluates the same OCL expression.
* **OCL2IQ** graph patterns automatically derived from the same OCL expression by a prototype partial implementation of the proposed mapping, likewise interpreted incrementally by EMF-IncQuery (new contribution extending previous Train Benchmark reports).


### Environment

Dell Latitude E5420 Laptop, Intel Core i5-2430M @ 2.4Ghz CPU, 16GB of DDR3-1066/1333 RAM, Samsung SSD 830; Eclipse Kepler on Java SE 1.7.0_05-b06 (with 2G maximum heap size) on Windows 7 x64; Eclipse OCL pre-release version 3.4.0.v20140124-1452, EMF-IncQuery 0.8.0 (nightly at 2014-03-05).


## Results

### UserScenario measurements

<table border="1" cellpadding="1" cellspacing="1">
<tbody>
<tr>
<th colspan="2" rowspan="1" scope="row"><em><u>UserScenario</u></em></th>
<th colspan="4" rowspan="1" scope="col">Performance on instance models</th>
</tr>
<tr>
<th colspan="2" rowspan="1" scope="row">Model size (#of nodes+edges)</th>
<td class="rteright">113K</td>
<td class="rteright">213K</td>
<td class="rteright">435K</td>
<td class="rteright">867K</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">Java</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">39 335</td>
<td class="rteright">169 867</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">36 248</td>
<td class="rteright">167 891</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">11 558</td>
<td class="rteright">14 009</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">11 116</td>
<td class="rteright">36 157</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">7 050</td>
<td class="rteright">32 237</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">9 129</td>
<td class="rteright">15 304</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL-CG</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">33 160</td>
<td class="rteright">126 461</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">30 204</td>
<td class="rteright">126 723</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">12 148</td>
<td class="rteright">17 755</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL-IA</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">12 578</td>
<td class="rteright">36 444</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">58 675</td>
<td class="rteright">331 523</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">15 864</td>
<td class="rteright">26 073</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">EMF-IncQuery</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">4 635</td>
<td class="rteright">6 142</td>
<td class="rteright">4 491</td>
<td class="rteright">11 466</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">2</td>
<td class="rteright">2</td>
<td class="rteright">1</td>
<td class="rteright">1</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">55 993</td>
<td class="rteright">
<p>108 435</p>
</td>
<td class="rteright">196 051</td>
<td class="rteright">392 522</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL2IQ</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">4 904</td>
<td class="rteright">6 205</td>
<td class="rteright">4 373</td>
<td class="rteright">10 485</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">2</td>
<td class="rteright">1</td>
<td class="rteright">1</td>
<td class="rteright">1</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">58 193</td>
<td class="rteright">118 319</td>
<td class="rteright">207 120</td>
<td class="rteright">412 347</td>
</tr>
</tbody>
</table>

### ModelXFormScenario measurements

<table border="1" cellpadding="1" cellspacing="1">
<tbody>
<tr>
<th colspan="2" rowspan="1" scope="row"><em><u>ModelXFormScenario</u></em></th>
<th colspan="4" rowspan="1" scope="col">Performance on instance models</th>
</tr>
<tr>
<th colspan="2" rowspan="1" scope="row">Model size (#of nodes+edges)</th>
<td class="rteright">113K</td>
<td class="rteright">213K</td>
<td class="rteright">435K</td>
<td class="rteright">867K</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">Java</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">37 916</td>
<td class="rteright">135 652</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">35 516</td>
<td class="rteright">134 468</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">12 031</td>
<td class="rteright">16 672</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">12 973</td>
<td class="rteright">33 164</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">6 391</td>
<td class="rteright">29 199</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">9 087</td>
<td class="rteright">14 020</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL-CG</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">33 659</td>
<td class="rteright">114 238</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">29 031</td>
<td class="rteright">100 660</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">12 110</td>
<td class="rteright">17 039</td>
<td class="rteright">&nbsp;</td>
<td class="rteright">&nbsp;</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL-IA</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">13 111</td>
<td class="rteright">36 487</td>
<td class="rteright">145 875</td>
<td class="rteright">741 238</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">64</td>
<td class="rteright">64</td>
<td class="rteright">48</td>
<td class="rteright">61</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">12 820</td>
<td class="rteright">20 108</td>
<td class="rteright">36 127</td>
<td class="rteright">67 042</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">EMF-IncQuery</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">5 439</td>
<td class="rteright">1 949</td>
<td class="rteright">4 377</td>
<td class="rteright">11 772</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">6</td>
<td class="rteright">5</td>
<td class="rteright">4</td>
<td class="rteright">4</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">55 251</td>
<td class="rteright">102 274</td>
<td class="rteright">198 060</td>
<td class="rteright">386 982</td>
</tr>
<tr>
<th colspan="1" rowspan="3" scope="row">OCL2IQ</th>
<td>Batch Validation Time [ms]</td>
<td class="rteright">5 268</td>
<td class="rteright">2 570</td>
<td class="rteright">3 562</td>
<td class="rteright">9 197</td>
</tr>
<tr>
<td>Continuous Validation Time [ms]</td>
<td class="rteright">22</td>
<td class="rteright">21</td>
<td class="rteright">18</td>
<td class="rteright">12</td>
</tr>
<tr>
<td>Memory Footprint [kB]</td>
<td class="rteright">55 684</td>
<td class="rteright">101 024</td>
<td class="rteright">201 437</td>
<td class="rteright">399 356</td>
</tr>
</tbody>
</table>

### Analysis

The incremental strategy of EMF-IncQuery performs extremely well in the "Continuous Validation" workload, delivering practically immediate feedback after model manipulation, at the cost of increased memory footprint. Furthermore, comparison against benchmark instances with different model sizes confirms the theoretical result that this "Continuous Validation" time is practically independent of the size of unchanging parts of the model;EMF-IncQuery memory consumption and "Batch Validation" time was found to scale approximately proportionally to model size, while OCL execution times are between a linear and quadratic proportion to model size. Finally, the graph queries automatically generated using the proposed transformation (OCL2IQ) perform similarly to manually written EMF-IncQuery code (EIQ), outperforming pure Java as well as stateless or incremental OCL-based approaches.

The advantage of graph patterns at "Batch Validation" time likely stems from automatic query planning, while "Continuous Validation"  times are a consequence of the deep caching of the Rete incremental evaluation strategy; these are two of the many potential benefits of the proposed approach. Thus translating OCL code to graph patterns is justified in this scenario.

The "Continuous Validation'' times for OCL-IA are significantly worse in case of the UserScenario workload than with the alternative model manipulation workload ModelXFormScenario. The reason is that ModelXFormScenario clears the exit reference, making OCL-IA re-evaluation quick after the change, leading to efficient incrementality; while UserScenario clears the entry reference, which makes re-evaluation expensive. EIQ and OCL2IQ are much less sensitive to this option, in line with theoretical predictions.


### Remarks and Threats to Validity

Diverging from previous Train Benchmark experiments at the suggestion of Eclipse OCL leader Ed Willink, OCL evaluation was not invoked by substituting each model element as self, but only on a prefiltered list of instances of the context type of the constraint.  

Note that the OCL query was produced by non-experts. Hand-optimized queries may perform better. However, the OCL2IQ approach received the same unoptimized query as input, so the comparison is fair.

The benchmark scenario was deliberately chosen as one where incremental approaches have potential advantages, and the selected query was complex to increase the role of automatic query optimization. Therefore the results do not show universal superiority of one tool over another, merely produce evidence that the proposed approach has legitimate use cases.  


## Reproduction

### OCL2IQ transformation

A prototype partial implementation of the proposed transformation is available as an Eclipse plug-in project at github, with examples of usage here. Important notes:
*Currently only a subset of the transformation is actually implemented, sufficient for some tests as well as the benchmark presented [here](https://github.com/ujhelyiz/EMF-IncQuery-Examples/tree/master/ocl2iq/).
*In most cases, the transformation will indicate if the input OCL expression is not supported. This check, however, is currently incomplete; there are cases where the tool produces an output despite it not being a proper translation of the input. In particular, the set semantics of collection operations are not currently checked.
*In addition to the main graph pattern corresponding to the input OCL expression and auxiliary patterns called from it, the tool may output some unused auxiliary patterns due to sloppy software engineering. These superflous patterns are not transitively reachable from the main output patterns, and thus do not influence evaluation results or query performance. In the future, additional effort is required to tidy up the transformation code, so that no such auxiliary patterns are generated needlessly.

### Downloadable measurement setup

The attached [TrainBenchmark zip archive](https://github.com/FTSRG/publication-pages/wiki/Graph/trainbenchmark.zip) contains Eclipse project exports of the case study metamodel and instance models, benchmark implementations in the various tools, and the benchmark driver code. The code was largely the work of Benedek Izsó (except for the addition of OCL2IQ content), reused for this paper.
The additional download contains a replacement for the hu.bme.mit.Train.constraintCheck.incQuery.0.6 project, in order to run the OCL2IQ generated graph patterns in EMF-IncQuery instead of the original hand-written ones (EIQ), which was the original purpose of this project in the Train Benchmark.


## Acknowledgement

**This work was partially supported by the European Union and the State of Hungary, co-financed by the European Social Fund in the framework of TÁMOP 4.2.4. A/-11-1-2012-0001 ‘National Excellence Program’, and by the CERTIMOT (ERC\_HU-09-01-2010-0003) and EU FP7 MONDO (ICT-2013.1.2) projects.**


**Attachment:** 

[trainbenchmark.zip](https://github.com/FTSRG/publication-pages/wiki/Graph/trainbenchmark.zip)

[trainbenchmark-ocl2iq.zip](https://github.com/FTSRG/publication-pages/wiki/Graph/trainbenchmark-ocl2iq.zip)

[MODELS 2014 paper with Extended Appendix](https://github.com/FTSRG/publication-pages/wiki/Graph/models2014-ocl2iq-extended-version1.pdf)