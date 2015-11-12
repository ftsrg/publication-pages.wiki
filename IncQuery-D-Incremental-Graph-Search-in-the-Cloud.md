######_Tags: IncQuery publication_

Authors: Benedek Izsó, Gábor Szárnyas, István Ráth and Dániel Varró
This benchmark page was created to supplement the article: IncQuery-D: Incremental Graph Search in the Cloud.
The benchmark is based on the TrainBenchmark's RouteSensor well-formedness constraint. See the metamodel and the query description.


###Benchmarking environment

####Technical details

The exact versions of the used software tools and parameters of the measurement hardware are shown in the following list. Execution times were recorded using the System.nanoTime() but in the diagrams only milliseconds are shown.
* Software:
  * Ubuntu 12.10 64 bit
  * Oracle JDK 1.7
  * Neo4j 1.8
  * Akka 2.1.2
* Hardware:
  * CPU: 2 cores of an Intel® Xeon® Processor L5420 processor @ 2.5 GHz
  * 16 GB RAM


###Measurement process

####Generating instance models

We used the TrainBenchmark's generator project to generate the Neo4j GraphML files in different sizes. The model generator instantiated generated the property graph models in different sizes ranging from a few thousand elements up to approx. 8×106, to scale the experiment up to large model sizes reported in the industry. The generator randomly introduced faulty element configurations into the model (with approx. hit rates of 10% for the RouteSensor requirement).

###Generating graph segments

To create different shards, we derived a unique graph ("graph segment") for each virtual machine. We generate the graph segments by appending a number in front of each "idx" (our custom surrogate-key identifier). Note that the maximum idx in the size 2048 file is 11382691, so if we append a 40000000 (20000000, ...) in front and we'll get 4000000011382691 (~2 pow 52), which fits easily in a long.

```
cat testBig_User_512.graphml | sed s/idx\"\>/idx\"\>10000000/g > testBig_User_512_A.graphml
```
Script for generating all segments:
```
#!/bin/bash

graphs=(A B C D)

rm -rf segments
mkdir segments

for (( i = 0; i < ${#graphs[@]}; i++ )); do
    echo ${graphs[$i]}
    idx=$((i+1))    

	for f in *.graphml; do
    	echo $f;
        cat $f | sed "s/idx\">/idx\"\>${idx}0000000/g" > segments/${f/\.graphml/_${graphs[$i]}.graphml}
    done
done;
```

Separate scripts for each segments (e.g. if you wish to generate the models separately on each server):

```
for f in *.graphml; do
	echo $f;
    cat $f | sed "s/idx\">/idx\"\>10000000/g" > ~/bigmde/${f/\.graphml/_A.graphml}
done

for f in *.graphml; do
	echo $f;
    cat $f | sed "s/idx\">/idx\"\>20000000/g" > ~/bigmde/${f/\.graphml/_B.graphml}
done
	
for f in *.graphml; do
	echo $f;
    cat $f | sed "s/idx\">/idx\"\>30000000/g" > ~/bigmde/${f/\.graphml/_C.graphml}
done

for f in *.graphml; do
	echo $f;
    cat $f | sed "s/idx\">/idx\"\>40000000/g" > ~/bigmde/${f/\.graphml/_D.graphml}
done
```

###Settings

* See Neo4j's Linux specific notes and set up your Linux servers accordingly:
* Edit the /etc/security/limits.conf as root and add these two lines:

```
* your_username   soft    nofile  40000
* your_username   hard    nofile  40000
```
* Edit the /etc/pam.d/su file as root. Uncomment or add the following line:

```
session    required   pam_limits.so
```
* Restart the machine.