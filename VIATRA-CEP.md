######_Tags: CEP EMF Kinect model transformations publication streaming transformations viatra VIATRA-CEP_


###Introduction

Streaming model transformations represent a novel class of transformations dealing with models whose elements are continuously produced or modified by a background process. Executing streaming transformations requires efficient techniques to recognize the activated transformation rules on a potentially infinite input stream. Detecting a series of events triggered by compound structural changes is especially challenging for a high volume of rapid modifications, a characteristic of an emerging class of applications built on runtime models.

In this paper, we propose a novel approach for streaming model transformations by combining incremental model query techniques with complex event processing (CEP) and reactive (event-driven) transformations. The event stream is automatically populated from elementary model changes by the incremental query engine, and the CEP engine is used to identify complex event combinations, which are used to trigger the execution of transformation rules. We demonstrate our approach in the context of automated gesture recognition over live models populated by real-time Kinect sensor data.

###How to obtain the source code

The implementation consists of three main parts.

* The plug-in project [org.eclipse.viatra.cep.core.metamodels](http://git.eclipse.org/c/viatra2/org.eclipse.viatra2.emf.git/tree/plugins/org.eclipse.viatra.cep.core.metamodels) contains the Ecore metamodels used for modeling complex event patterns and the underlying automaton-based formalism for detecting event patterns.
* The plug-in project [org.eclipse.viatra.cep.core](http://git.eclipse.org/c/viatra2/org.eclipse.viatra2.emf.git/tree/plugins/org.eclipse.viatra.cep.core) contains the actual complex event processing engine, including an API.
* Plug-in projects [org.eclipse.viatra.cep.vepl](http://git.eclipse.org/c/viatra2/org.eclipse.viatra2.emf.git/tree/plugins/org.eclipse.viatra.cep.vepl) and [org.eclipse.viatra.cep.vepl.ui](http://git.eclipse.org/c/viatra2/org.eclipse.viatra2.emf.git/tree/plugins/org.eclipse.viatra.cep.vepl.ui) provide a textual domain-specific language (DSL) for modeling complex event patterns and the rules for executable actions.

The unit tests for the core plugin are located in plugin [org.eclipse.viatra.cep.core.tests](https://github.com/david-istvan/viatra-cep-eclipse-migration/tree/master/core/tests/org.eclipse.viatra.cep.core.tests).

For example codes see the [org.eclipse.viatra.cep.examples.core](https://github.com/david-istvan/viatra-cep-eclipse-migration/tree/master/examples/org.eclipse.viatra.cep.examples.core) plugin.


###Setting up the environment

Setting up the environment requires the following steps.

1. Download the latest [Eclipse Kepler Modeling package](http://www.eclipse.org/downloads/packages/eclipse-modeling-tools/keplerr).
2. Install the following plugins or import them into a running Eclipse instance:
  * [EMF-IncQuery 0.8.0](http://git.eclipse.org/c/incquery/)
  * V[IATRA2-EMF 0.7.0](http://git.eclipse.org/c/viatra2/org.eclipse.viatra2.emf.git/)
3. Import the above mentioned four CEP plugins.
4. Run a new Eclipse application with a run configuration containing all these plugins.


###Case study source code

The source code for the case study is available over [here](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect) as an Eclipse plug-in project. For running the example, you will need the following:

* GEF3D projects: **[org.eclipse.gef3d](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/org.eclipse.gef3d)**
* Jnect body model: **[org.jnect.bodymodel](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/jnect-modified/org.jnect.bodymodel)**
* Core Jnect framework: **[org.jnect.core](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/jnect-modified/org.jnect.core)**
* IncQuery body patterns: **[bodymodel.incquery](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/bodymodel.incquery)**
* Application: **[org.jnect.demo.incquery.app](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/org.jnect.demo.incquery.app)**
* IncQuery demo: **[org.jnect.demo.incquery](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/org.jnect.demo.incquery)**
* GEF demo: **[org.jnect.demo.gef](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/jnect-modified/org.jnect.demo.gef)**
* Federated model: **[hu.bme.mit.viatra.cep.jnect.bodies](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/hu.bme.mit.viatra.cep.jnect.bodies)**
* Patterns for the federated model: **[hu.bme.mit.viatra.cep.jnect.patterns](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/hu.bme.mit.viatra.cep.jnect.patterns)**
* Simulator for the federated model: **[hu.bme.mit.viatra.cep.jnect.simulator](https://github.com/david-istvan/viatra-cep-examples/tree/master/hu.bme.mit.incquery.cep.jnect/bodymodel/hu.bme.mit.viatra.cep.jnect.simulator)**
 