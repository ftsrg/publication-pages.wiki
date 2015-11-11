######_Tags: benchmarking publication_

1. Queries are the foundations of data intensive applications. In model-driven software engineering (MDSE), model queries are core technologies of tools and transformations. As software models are rapidly increasing in size and complexity, most MDSE tools frequently exhibit scalability issues that decrease developer productivity and increase costs. As a result, choosing the right model representation and query evaluation approach is a significant challenge for tool engineers. In the current paper, we aim to provide a benchmarking framework for the systematic investigation of query evaluation performance.

More specifically, we experimentally evaluate (existing and novel) query and instance model metrics to highlight which provide sufficient performance estimates for different MDSE scenarios in various model query tools. For that purpose, we also present a comparative benchmark, which is designed to differentiate model representation and graph query evaluation approaches according to their performance when using large models and complex queries.

**Authors**: [Benedek Izsó](https://www.inf.mit.bme.hu/members/izso), [Zoltán Szatmári](https://www.inf.mit.bme.hu/members/szatmari), [Gábor Bergmann](http://mit.bme.hu/~bergmann/en), [Ákos Horváth](http://mit.bme.hu/~ahorvath) and [István Ráth](https://www.inf.mit.bme.hu/members/rath)

###Case Study Overview

The benchmark uses a domain-specific model of a railway system that contains most typical class diagram constructs. This metamodel will be instantiated, and concepts of the metamodel can be used in queries.


####Metamodel

The metamodel is defined as an EMF metamodel:
![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/TrainMM.jpg)

A train _route_ can be defined by a set of sensors between two neighboring _signals_. The state of a signal can be stop (when it is red), go (when it is green) or _failure_. Sensors are associated with track _elements_, which can be a track segment or a _switch_. The status of a switch can be _left_, _right_, _straight_ or _failure_. A route can have associated _switch positions_, which describe the required state of a switch belonging to the route. Different route definitions can specify different states for a specific switch.


####Metrics

The following metrics were defined to characterize queries and models.

<table border="0" cellpadding="1" cellspacing="1" style="height:345px; width:223px">
<thead>
<tr>
<th scope="col" style="width:81px">Type</th>
<th scope="col" style="width:130px">Name</th>
</tr>
</thead>
<tbody>
<tr>
<td class="rtecenter" rowspan="8" style="background-color:rgb(255, 255, 255); width:81px">Model only</td>
<td style="width:130px">countNodes</td>
</tr>
<tr>
<td style="width:130px">countEdges</td>
</tr>
<tr>
<td style="width:130px">countTriples</td>
</tr>
<tr>
<td style="width:130px">countTypes</td>
</tr>
<tr>
<td style="width:130px">avgOutDegree</td>
</tr>
<tr>
<td style="width:130px">avgInDegree</td>
</tr>
<tr>
<td style="width:130px">maxOutDegree</td>
</tr>
<tr>
<td style="width:130px">maxInDegree</td>
</tr>
<tr>
<td class="rtecenter" rowspan="5" style="background-color:rgb(255, 255, 255); width:81px">Query only</td>
<td style="width:130px">numParameters</td>
</tr>
<tr>
<td style="width:130px">numVariables</td>
</tr>
<tr>
<td style="width:130px">numEdgeConstraints</td>
</tr>
<tr>
<td style="width:130px">numAttrChecks</td>
</tr>
<tr>
<td style="width:130px">nestedNacDepth</td>
</tr>
<tr>
<td class="rtecenter" colspan="1" rowspan="4" style="width:81px">Combined</td>
<td style="width:130px">countMatches</td>
</tr>
<tr>
<td style="width:130px">selectivity</td>
</tr>
<tr>
<td style="width:130px">absDifficulty</td>
</tr>
<tr>
<td style="width:130px">relDifficulty</td>
</tr>
</tbody>
</table>

####Model only metrics

* countNodes: Number of instance nodes of the graph model.
* countEdges: Number of instance edges of the model.
* countTriples: The sum of countNodes and coundEdges.
* countTypes: Number of object and relation types.
* avgOutDegree: Average outdegree of nodes.
* avgInDegree: Average indegree of nodes.
* maxOutDegree: Maximum outdegree of nodes.
* maxInDegree: Maximum indegree of nodes.


####Query only metrics

* numParameters: Number of query parameters to be returned.
* numVariables: Number of variables in a query.
* numEdgeConstraints: Nunber of relation type constraints.
* numAttrChecks: Number of attribute check expressions.
* nestedNacDepth: The maximum level of nested negations.


####Hyprid (model and query) metrics

* selectivity: Number of matches divided by the number of model elements.
* absDifficulty: Sum( ln(1+|c|) ), where |c| is the number of ways a c constraint can be satisfied.
* relDifficulty: Sum( ln(1+|c|) )-ln(1+countMatches)


####Query series

Six query series were defined, where in each series queries are scaled in (at least) one query metric. The following table summarizes what is the complexity of the defined series:

<table border="0" cellpadding="1" cellspacing="1" style="width:500px">
<thead>
<tr>
<th scope="col">Query series</th>
<th scope="col">numParameters</th>
<th scope="col">numVariables</th>
<th scope="col">numEdgeConstraints</th>
<th scope="col">numAttrChecks</th>
<th scope="col">nestedNacDepth</th>
</tr>
</thead>
<tbody>
<tr>
<td style="background-color:rgb(255, 255, 255)">Param</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">1-5</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">8</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">8</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">0</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">0</td>
</tr>
<tr>
<td>ParamCircle</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">1-5</td>
<td class="rtecenter">6</td>
<td class="rtecenter">6</td>
<td class="rtecenter">0</td>
<td class="rtecenter">0</td>
</tr>
<tr>
<td style="background-color:rgb(255, 255, 255)">Locals</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">1</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">3-7</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">6</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">0</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">0</td>
</tr>
<tr>
<td>Refs</td>
<td class="rtecenter">1</td>
<td class="rtecenter">5</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">4-7</td>
<td class="rtecenter">0</td>
<td class="rtecenter">0</td>
</tr>
<tr>
<td style="background-color:rgb(255, 255, 255)">Checks</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">1</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">5-11</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">4-10</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">0-6</td>
<td class="rtecenter" style="background-color:rgb(255, 255, 255)">0</td>
</tr>
<tr>
<td>Neg</td>
<td class="rtecenter">2-6</td>
<td class="rtecenter">3-11</td>
<td class="rtecenter">1-5</td>
<td class="rtecenter">1</td>
<td class="rtecenter" style="background-color:rgb(191, 191, 255)">0-10</td>
</tr>
</tbody>
</table>

####Param and ParamCircle

The following figure depicts the Param, and the less complex ParamCircle patterns graphically:

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/q_paramcircle2.png)

The query body is the same for all patterns in this series, but the first query returns only routes (filled with blue), then the next query adds sen2, then sw, etc.


####Locals

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/q_locals.png)

The five patterns of the locals series depicted above. Circles represent object type constraints, while edges the relation type constraints. Unfilled circles show the returned parameter. In all cases there are 6 edge constraints, and the local variables are scaled from 3 up to 7 elements.


####Refs

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/q_refs.png)

The Refs series displayed similarly as the Locals series above. However, here the number of local variables are the same (five), and the number of reference constraints varying starting from four, up to seven.


####Checks

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/q_checks2.png)

The type constraints of the Checks queries are the same, but a new check constraint is added to each query, thus the number of attribute checks are ranging from zero to four. Here, the filters are done based on the length and year value of seg1 and seg2.


####Neg

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/q_negs2.png)

For this query, at the lowest level a segment is selected with length less than ten. Next, each new query matches a new segment, and calls the previous pattern negatively. This way the number of nested negations are scaled from zero to five.


####Instance model generation

The following table displays characteristics and metrics of generated instance models:

<table border="0" cellpadding="1" cellspacing="1" style="width:500px">
<tbody>
<tr>
<td><strong>Model Family</strong></td>
<td><strong>Model structure</strong></td>
<td><strong>countNodes</strong></td>
<td><strong>countEdges</strong></td>
<td><strong>countTriples</strong></td>
<td><strong>countTypes</strong></td>
<td><strong>avgOutDegree</strong></td>
<td><strong>avgInDegree</strong></td>
<td><strong>maxOutDegree</strong></td>
<td><strong>maxInDegree</strong></td>
</tr>
<tr>
<td>A</td>
<td>Regular</td>
<td>63289</td>
<td>1646386</td>
<td>1811752</td>
<td>7</td>
<td>26.01</td>
<td>26.01</td>
<td>63288</td>
<td>44</td>
</tr>
<tr>
<td>A</td>
<td>Binomial</td>
<td>63289</td>
<td>1649179</td>
<td>1814545</td>
<td>7</td>
<td>26.06</td>
<td>26.06</td>
<td>63288</td>
<td>69</td>
</tr>
<tr>
<td>A</td>
<td>HyperGeo</td>
<td>63289</td>
<td>1646386</td>
<td>1811752</td>
<td>7</td>
<td>26.01</td>
<td>26.01</td>
<td>63288</td>
<td>74</td>
</tr>
<tr>
<td>A</td>
<td>Scalefree</td>
<td>63289</td>
<td>1660033</td>
<td>1825399</td>
<td>7</td>
<td>26.23</td>
<td>26.23</td>
<td>63288</td>
<td>10390</td>
</tr>
<tr>
<td>B</td>
<td>Regular</td>
<td>3954</td>
<td>102839</td>
<td>113170</td>
<td>7</td>
<td>26.01</td>
<td>26.01</td>
<td>3953</td>
<td>44</td>
</tr>
<tr>
<td>B</td>
<td>Binomial</td>
<td>3954</td>
<td>102984</td>
<td>113315</td>
<td>7</td>
<td>26.05</td>
<td>26.05</td>
<td>3953</td>
<td>64</td>
</tr>
<tr>
<td>B</td>
<td>HyperGeo</td>
<td>3954</td>
<td>102839</td>
<td>113170</td>
<td>7</td>
<td>26.01</td>
<td>26.01</td>
<td>3953</td>
<td>69</td>
</tr>
<tr>
<td>B</td>
<td>Scalefree</td>
<td>3954</td>
<td>96029</td>
<td>106360</td>
<td>7</td>
<td>24.29</td>
<td>24.29</td>
<td>3953</td>
<td>918</td>
</tr>
<tr>
<td>C</td>
<td>Regular</td>
<td>120001</td>
<td>1040000</td>
<td>1280001</td>
<td>7</td>
<td>8.67</td>
<td>8.67</td>
<td>120000</td>
<td>13</td>
</tr>
<tr>
<td>C</td>
<td>Binomial</td>
<td>120001</td>
<td>1041323</td>
<td>1281324</td>
<td>7</td>
<td>8.68</td>
<td>8.68</td>
<td>120000</td>
<td>30</td>
</tr>
<tr>
<td>C</td>
<td>HyperGeo</td>
<td>120001</td>
<td>1040000</td>
<td>1280001</td>
<td>7</td>
<td>8.67</td>
<td>8.67</td>
<td>120000</td>
<td>29</td>
</tr>
<tr>
<td>C</td>
<td>Scalefree</td>
<td>120001</td>
<td>1012858</td>
<td>1252859</td>
<td>7</td>
<td>8.44</td>
<td>8.44</td>
<td>120000</td>
<td>8929</td>
</tr>
</tbody>
</table>
####Model family

For the benchmark three model families (A, B and C) were generated. Models of the A family are large models (containing 1.8M elements), and have relatively large (~26) average outdegree of nodes. The B model family contains smaller models (with 113k elements), but have the same ~26 average outdegree of nodes. For the C family, the average outdegree was lowered (to ~8), but the size of the models are larger, containing 1.2M elements.


####Model structure

The distribution of typed edges for a given object type was also considered. Four distributions were generated: regular, binomial, hyper geometric and scale-free. Such distributions were analyzed, for example social networks or molecular structures show scale-free characteristics. For example the binomial model structure means: the number of outgoing and incoming edges of nodes with a fixed type shows binomial distribution for a given relation type.

###Benchmark description

The benchmark simulates a typical model validation scenario in a model-driven system development process. A benchmark scenario is built up from well defined phases, executed (and measured) them one after another in the following order:

####Phases:

* **Read**: In the first phase, the previously generated instance model is loaded from hard drive to memory. This includes parsing of the input, as well as initializing data structures of the tool. The latter can consume minimal time for a tool that performs only local search, but for incremental tools indexes or in-memory caches are initialized.
* **Check, re-check**: In the check phases the instance model is queried for invalid elements. This can be as simple as reading the results from cache, or the model can be traversed based on some index. Theoretically, cache or index building can be deferred from the read phase to the check phase, but it depends on the actual tool implementation. To the end of this phase, erroneous objects must be available in a list.


###Technical details

####Measurement environment

The exact versions of the used software tools and parameters of the measurement hardware are shown in the following list.

* Measured tools

<table border="0" cellpadding="1" cellspacing="1" style="width:500px">
<thead>
<tr>
<th scope="col">Tool</th>
<th scope="col">Model lang.</th>
<th scope="col">Query lang.</th>
<th scope="col">Tool version</th>
</tr>
</thead>
<tbody>
<tr>
<td style="background-color:rgb(255, 255, 255)">Java</td>
<td style="background-color:rgb(255, 255, 255)">EMF</td>
<td style="background-color:rgb(255, 255, 255)">Java</td>
<td style="background-color:rgb(255, 255, 255)">6.0</td>
</tr>
<tr>
<td><a href="http://eclipse.org/incquery">EMF-IncQuery</a></td>
<td>EMF</td>
<td>IQPL</td>
<td>0.7.0</td>
</tr>
<tr>
<td style="background-color:rgb(255, 255, 255)"><a href="http://www.openrdf.org/">Sesame</a></td>
<td style="background-color:rgb(255, 255, 255)">RDF</td>
<td style="background-color:rgb(255, 255, 255)">SPARQL</td>
<td style="background-color:rgb(255, 255, 255)">2.5.0</td>
</tr>
</tbody>
</table>

* Environment
  * [Eclipse: Juno](http://www.eclipse.org/)
  * Java version 1.6
  * [Ubuntu](http://www.ubuntu.com/) precise 64 bit
* Hardware
  * CPU: Intel(R) Xeon(R) CPU L5420 @2.50 GHz
  * 32 GB RAM

####Measurement procedure

The benchmark procedure is implemented as Java applications (or Eclipse Application where necessary). The binaries are independent (i.e.: jar-s are not included which are not dependencies), and the tests are executed in different JVMs in a fully automated way.
To reproduce our measurement please follow these steps:

1. Setup the 64 bit Linux environment with Java and Eclipse
2. Checkout the metamodel project into an Eclipse workspace from SVN:
  * [hu.bme.mit.Train](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.Train/)
3. In a runtime Eclipse (where the metamodel plug-in is loaded) checkout the benchmark projects from SVN:
  * [hu.bme.mit.Train.common](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.common/)n
  * [hu.bme.mit.Train.constraintCheck](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.constraintCheck/)
  * [hu.bme.mit.Train.constraintCheck.java2](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.Train.constraintCheck.java2/)
  * [hu.bme.mit.Train.constraintCheck.incQuery.0.6](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.constraintCheck.incQuery.0.6/)
  * [hu.bme.mit.Train.constraintCheck.incQuery.0.6.patterns](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.constraintCheck.incQuery.0.6.patterns/)
  *[ hu.bme.mit.Train.constraintCheck.sesame](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.constraintCheck.sesame/)
4. Checkout the instance model project holder from SVN:
  * [hu.bme.mit.Train.InstanceModels](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/models/trainBenchmark/hu.bme.mit.Train.InstanceModels/)
  * [hu.bme.mit.Train.generatorProb](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.Train.generatorProb/)
  * [hu.bme.mit.Train.generatorProb.incQuery](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.Train.generatorProb.incQuery/)
5. In the RuntimeConstants.java file of the hu.bme.mit.Train.common project set workspacePath to point to the workspace containing the hu.bme.mit.Train.InstanceModel project.
6. Instance models can be generated automatically with the generator above. After the generation, there must be an EMF model in files e.g.: hu.bme.mit.Train.InstanceModels/models/*.concept.
7. Testcases must be exported to runnable JAR files (Java and Sesame) or to Eclipse products (for EMF-IncQuery).
8. The whole benchmark can be run automatically with the help of scripts in [hu.bme.mit.Train.tests.nativ.](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/hu.bme.mit.Train.tests.nativ/) (See scripts/runTestsBA.sh.)

To calculate metrics on EMF models, use the [hu.bme.mit.metrics project](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.metrics/) from SVN.


###Measurement results

The measurements were performed ten times, the raw results can be downloaded [here](http://trainbenchmark.inf.mit.bme.hu/ase13_TB_results/res200_all.ods).  The [metrics are exported into CSV](http://trainbenchmark.inf.mit.bme.hu/ase13_TB_results/res200_met.csv) (calculated automatically by [our metrics analyzer](https://viatra.inf.mit.bme.hu/svn/incquery/trunk/examples/code/trainBenchmark/metrics/hu.bme.mit.metrics/)) are exported into CSV, and the measured benchmark results into another file. The correlation analysis was performed by [this R script](http://trainbenchmark.inf.mit.bme.hu/ase13_TB_results/metrics.R), which results were fed into Excel to generate the following spider charts. These diagram show Kendall's tau rank correlation with the measured value (memory, read, check) for a given tool, where the p significance value is less than 0.001.

For the tabular overview see the following figure ([available in greater resolution](https://incquery.net/sites/incquery.net/files/attachments/ase13_spider.pdf)), where tools are listed in one line, and phases in columns.

![](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/spider6.png)

**Attachment:**
 
[ase13 Spider Charts](https://github.com/FTSRG/publication-pages/wiki/A-Benchmark/spider6.png)