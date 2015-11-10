######_Tags: EMF-IncQuery publication_

In the MODELS2010 article _Incremental Model Queries over EMF Models_ we introduced EMF-IncQuery, a framework for defining declarative queries over EMF models, and executing them efficiently without manual coding}. For the query language, we reuse the concepts of graph patterns as a concise and easy way to specify complex structural model queries. High runtime performance is achieved by adapting incremental graph pattern matching techniques. This webpage displays the technicalities of the case-study used in the paper.


###Authors

[Gábor Bergmann](http://mit.bme.hu/~bergmann/en), [Ákos Horváth](http://mit.bme.hu/~ahorvath), István Ráth, Dániel Varró, András Balogh, Zoltán Balogh and András Ökrös


###Case study: AUTOSAR

In the paper, we demonstrate our model query technique by checking well-formedness constraints over AUTOSAR models. AUTOSAR (Automotive Open System Architecture, AUTOSAR}) is an open and standardized automotive software architecture, jointly developed by automobile manufacturers, suppliers and tool developers. The objectives of the AUTOSAR partnership include the implementation and standardization of basic system functions while providing a highly customizable platform which continues to encourage competition on innovative functions. The common standard should help the integration of functional modules from multiple suppliers and increase scalability to different vehicle and platform variants. It aims to be prepared for the upcoming technologies and to improve cost-efficiency without making any compromise with respect to quality.


###The Example Validation Rules

This section presents three well-formedness constraints from the AUTOSAR standard, which form the basis of our measurements.


####ISignal constraint check

The two metamodel elements for this constraint are SystemSignal and ISignal. A SystemSignal is the smallest unit of data (it is unique per System) and it is characterized by its length (in bits). (Also two optional elements can be specified, Datatypes and DataPrototype constants, but they are not used in this example.) An ISignal must be created for each SystemSignal (these will be the signals of the Interaction Layer). Its graph pattern representation: