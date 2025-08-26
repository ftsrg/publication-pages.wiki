# Model-driven Framework for Design Space Exploration

## Abstract

Design space exploration (DSE) aims at searching through various models representing different design candidates to support activities like configuration design of critical systems or automated maintenance of IT systems. In model-driven engineering, DSE is applied to find instance models that are (i) reachable from an initial model with a sequence of transformation rules and (ii) satisfy a set of structural and numerical constraints.

## Publication

**Paper:** A model-driven framework for guided design space exploration  
**Authors:** Ábel Hegedüs, Ákos Horváth, István Ráth, Dániel Varró  
**Conference:** 26th IEEE/ACM International Conference on Automated Software Engineering (ASE), 2011  
**Pages:** 173–182  
**Publisher:** IEEE Computer Society  
**DOI:** [10.1109/ASE.2011.6100051](https://doi.org/10.1109/ASE.2011.6100051)  
**Award:** ACM Distinguished Paper Award at ASE 2011

**Extended Journal Version:**  
**Journal:** Automated Software Engineering  
**Volume:** 22, pages 399–436 (2015)  
**DOI:** [10.1007/s10515-014-0163-1](https://doi.org/10.1007/s10515-014-0163-1)

## Citation

```bibtex
@inproceedings{hegedus2011model,
  title={A model-driven framework for guided design space exploration},
  author={Heged{\H{u}}s, {\'A}bel and Horv{\'a}th, {\'A}kos and R{\'a}th, Istv{\'a}n and Varr{\'o}, D{\'a}niel},
  booktitle={26th IEEE/ACM International Conference on Automated Software Engineering (ASE)},
  pages={173--182},
  year={2011},
  organization={IEEE Computer Society},
  doi={10.1109/ASE.2011.6100051}
}
```

**Tags:** `design-space-exploration`, `model-driven-engineering`, `VIATRA2`, `transformation`, `optimization`


## How to get it?

> **📁 Code Archive Notice:** The DSE framework code is archived at [github.com/ftsrg/viatra-svn-archive](https://github.com/ftsrg/viatra-svn-archive/tree/main/dse). Current DSE development has moved to [github.com/eclipse-viatra/org.eclipse.viatra](https://github.com/eclipse-viatra/org.eclipse.viatra).

The source code of the DSE framework is available for evaluation in the archived repository of VIATRA2. If you have any questions, contact Ábel Hegedüs.

### DSE core

The common code base that defines the concepts of the DSE framework, such as the search tree, exploration strategy, solver environment, and the extensions for enabling DSE over VIATRA.

* https://github.com/ftsrg/viatra-svn-archive/tree/main/dse
  * org.eclipse.viatra2.dse.core: includes framework independent code
    * requires org.eclipse.viatra2.gtasm.patternmatcher.incremental.rete
  * org.eclipse.viatra2.dse.viatra: includes VIATRA specific specifics
    * requires VIATRA to be installed (see update site)
  * e.hu/svn/core/branches/traceengine/org.eclipse.viatra2.core2: this is a modified version of core project of VIATRA2, it includes a tree-based transaction manager which helps the DSE engine 


### Quick fix

We have developed an extension for the DSE framework to generate quick fixes for domain-specific modeling languages. You can find out about the details in our VL/HCC 2011 paper and this page.

* Requires STP BPMN from the Eclipse update site (SOA development, BPMN project feature)
* Requires DSE core projects
* Required additional projects (https://github.com/ftsrg/viatra-svn-archive/tree/main/experimental/dseExtensions/)
  * org.eclipse.viatra2.dse.quickfix
  * org.eclipse.viatra2.dse.quickfix.bpmn
* Optional (for invoking quick fixing from VIATRA UI)
  * org.eclipse.viatra2.dse.visualisation
  * org.eclipse.viatra2.dse.quickfix.gui


### Guided DSE

Since exhaustive exploration of the design space is infeasible for large models, the traversal is often guided by hints, derived by system analysis, to prioritize the next states to traverse (selection criteria) and to avoid searching unpromising states (cut-off criteria). In our ASE 2011 paper, we define an exploration approach where selection and cut-off criteria are defined using dependency analysis of transformation rules and an algebraic abstraction (details about the criteria and evaluation algorithm was published in our PNGT 2010 paper).

* https://github.com/ftsrg/viatra-svn-archive/tree/main/experimental/dseExtensions/
  * org.cs3.svf.bundle
    * includes Condor dependency analyzer
  * org.eclipse.viatra2.dse.guided.graph
    * EMF-based dependency graph definition and handling
  * org.eclipse.viatra2.dse.guided
    * Exploration strategies, criteria definition and evaluation, extended search tree
    * Requires CPLEX for ILP solving (strategies guided, petrionly, petripriority)
  * org.eclipse.viatra2.dse.application
    * Application for easy testing
    * TransformationApplication handles invocation from command line
      * see displayHelp() for usage
    * TransformationApplicationRuntime handles running as Eclipse application
      * specify parameters in getSolvers, getDomains, getProblems


### Example models

You can find the case study examples that were used to evaluate the framework on the publicly accessible archive in the following project: https://github.com/ftsrg/viatra-svn-archive/tree/main/experimental/dseExtensions/org.eclipse.viatra2.dse.examples

* Quick fix
  * List of errors: cases/bpmn/ms/Errors2.txt
  * VPM files for running from VIATRA UI: case/bpmn/ms
    * Open one of the .vpml files found in the cases/bpmn/ms (e.g. bpmn_CReg_Macro_Error.vpml using the VIATRA2 perspective). Drag first bpmn_helper2.vtcl then bpmn_fix2.vtcl from cases/bpmn/ onto "modelspace0" in the Modelspaces view. If the transformation definitions loaded successfully, bring up the local menu of bpmn_fix2 and select "Run Quick Fix Solver". In the input dialog, open the tree view in the bottom to bpmn.models.Macro and double-click it (this sets the first parameter, the model we're working on), next double click on "GW1" in bpmn.models.Macro.Pool (this sets up the second parameter, the element to be fixed), finally type "no" or "false" at the end of the input string (this sets up the third parameter, which if "true" will try to visualize the search tree in the VIATRA2 visualisation view). You should see the results of the search in the VIATRA2 Textual output view. This requires the quickfix.gui to be loaded into the runtzime eclipse.
  * Models for Quick fix in BPMN editor: cases/bpmn/examples
    * Centralized Register - WITH ERRORS
    * Procurement - WITH ERRORS
    * Open one of the .bpmn files found in the cases/bpmn/examples project (e.g. Macro.bpmn from cases/bpmn/examples/Centralized%20Register%20-%20WITH%20ERRORS/ with the graphical Eclipse BPMN edior). It should signal some errors in the Problems view, if you bring up the local menu (right click) on any of them, there will be a "Quick fix" option and that calls our framework and should find some fixes. This requires the quickfix.bpmn project to be loaded into the runtime eclipse.
  * Guided DSE
    * Cloud configuration case study: cases/cloud
    * Service reconfiguration case study: cases/service  