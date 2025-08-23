#!/usr/bin/env python3
import re
import json
import os

# Mapping of paper titles to PDF filenames (based on the report)
PDF_MAPPING = {
    "The Train Benchmark: Cross-Technology Performance Evaluation of Continuous Model Queries": "The_Train_Benchmark__Cross-Technology_Performance_Evaluation_of_Continuous_Model.pdf",
    "Effects of Graph Transformation Rules to Design Space Exploration Problems": "Effects_of_Graph_Transformation_Rules_to_Design_Space_Exploration_Problems.pdf",
    "Local search-based pattern matching features in EMF-IncQuery": "Local_search-based_pattern_matching_features_in_EMF-IncQuery.pdf",
    "VIATRA 3: A Reactive Model Transformation Platform": "Viatra_3___A_Reactive_Model_Transformation_Platform.pdf",
    "EMF-IncQuery: An Integrated Development Environment for Live Model Queries": "EMF-IncQuery__An_Integrated_Development_Environment_for_Live_Model_Queries.pdf",
    "Performance Comparison of Query-based Techniques for Anti-Pattern Detection": "Performance_Comparison_of_Query-based_Techniques_for_Anti-Pattern_Detection.pdf",
    "A model-driven framework for guided design space exploration": "A_model-driven_framework_for_guided_design_space_exploration.pdf",
    "Translating OCL to Graph Patterns": "Translating_OCL_to_Graph_Patterns.pdf",
    "Multi-Objective Optimization in Rule-Based Design Space Exploration": "Multi-Objective_Optimization_in_Rule-Based_Design_Space_Exploration.pdf",
    "Query-driven incremental synchronization of view models": "Query-driven_incremental_synchronization_of_view_models.pdf",
    "Query-driven soft traceability links for models": "Query-driven_soft_traceability_links_for_models.pdf",
    "Validation of Derived Features and Well-Formedness Constraints in DSLs": "Validation_of_Derived_Features_and_Well-Formedness_Constraints_in_DSLs_by_mappin.pdf",
    "Towards Precise Metrics for Predicting Graph Query Performance": "Towards_Precise_Metrics_for_Predicting_Graph_Query_Performance.pdf",
    "PN2SC Case Study: An EMF-IncQuery solution": "PN2SC_Case_Study__An_EMF-IncQuery_solution.pdf",
    "A survey and comparison of transformation tools based on the transformation tool contest": "A_survey_and_comparison_of_transformation_tools_based_on_the_transformation_tool.pdf",
    "Integrating Efficient Model Queries in State-of-the-art EMF Tools": "Integrating_Efficient_Model_Queries_in_State-of-the-art_EMF_Tools.pdf",
    "Query-driven soft interconnection of EMF models": "Query-driven_soft_interconnection_of_EMF_models.pdf",
    "Derived Features for EMF by Integrating Advanced Model Queries": "Derived_Features_for_EMF_by_Integrating_Advanced_Model_Queries.pdf",
    "Dynamic Backward Slicing of Model Transformations": "Dynamic_Backward_Slicing_of_Model_Transformations.pdf",
    "Incremental pattern matching for the efficient computation of transitive closure": "Incremental_pattern_matching_for_the_efficient_computation_of_transitive_closure.pdf",
    "Replaying Execution Trace Models for Dynamic Modeling Languages": "Replaying_Execution_Trace_Models_for_Dynamic_Modeling_Languages.pdf",
    "Quick fix generation for DSMLs": "Quick_fix_generation_for_DSMLs.pdf",
    "Solving the TTC 2011 Reengineering Case with VIATRA2": "Solving_the_TTC_2011_Reengineering_Case_with_VIATRA2.pdf",
    "Saying Hello World with VIATRA2 - A Solution to the TTC 2011 Instructive Case": "Saying_Hello_World_with_VIATRA2_-_A_Solution_to_the_TTC_2011_Instructive_Case.pdf",
    "A Graph Query Language for EMF models": "A_Graph_Query_Language_for_EMF_models.pdf",
    "Visualization of Traceability Models with Domain-specific Layouting": "Visualization_of_Traceability_Models_with_Domain-specific_Layouting.pdf",
    "Static Type Checking of Model Transformation Programs": "Static_Type_Checking_of_Model_Transformation_Programs.pdf",
    "Back-annotation of Simulation Traces with Change-Driven Model Transformations": "Back-annotation_of_Simulation_Traces_with_Change-Driven_Model_Transformations.pdf",
    "Incremental Evaluation of Model Queries over EMF Models": "Incremental_Evaluation_of_Model_Queries_over_EMF_Models.pdf",
    "Experimental Assessment of Combining Pattern Matching Strategies with VIATRA2": "Experimental_Assessment_of_Combining_Pattern_Matching_Strategies_with_VIATRA2.pdf",
    "From BPEL to SAL and Back: a Tool Demo on Back-Annotation with VIATRA2": "From_BPEL_to_SAL_and_Back__a_Tool_Demo_on_Back-Annotation_with_VIATRA2.pdf",
    "Towards Guided Trajectory Exploration of Graph Transformation Systems": "Towards_Guided_Trajectory_Exploration_of_Graph_Transformation_Systems.pdf",
    "CSP(M): Constraint Satisfaction Problem over Models": "CSP_M___Constraint_Satisfaction_Problem_over_Models.pdf",
    "Efficient Model Transformations by Combining Pattern Matching Strategies": "Efficient_Model_Transformations_by_Combining_Pattern_Matching_Strategies.pdf",
    "BPMN to BPEL case study solution in VIATRA2": "BPMN_to_BPEL_case_study_solution_in_VIATRA2.pdf",
    "Generic Static Analysis of Transformation Programs": "Generic_Static_Analysis_of_Transformation_Programs.pdf",
    "Static Type Checking of Model Transformations by Constraint Satisfaction Programming": "Static_Type_Checking_of_Model_Transformations_by_Constraint_Satisfaction_Program.pdf",
    "Static Analysis of Model Transformations": "Static_Analysis_of_Model_Transformations.pdf",
    "A Benchmark Evaluation of Incremental Pattern Matching in Graph Transformation": "A_Benchmark_Evaluation_of_Incremental_Pattern_Matching_in_Graph_Transformation.pdf",
    "Incremental graph pattern matching and applications": "Incremental_graph_pattern_matching_and_applications.pdf",
    "Automating Model Transformation by Example Using Inductive Logic Programming": "Automating_Model_Transformation_by_Example_Using_Inductive_Logic_Programming.pdf",
    "Recursive Graph Pattern Matching: With Magic Sets and Global Search Plans": "Recursive_Graph_Pattern_Matching__With_Magic_Sets_and_Global_Search_Plans.pdf",
    "Generation of Sierpinski Triangles: A Case Study for Graph Transformation Tools": "Generation_of_Sierpinski_Triangles__A_Case_Study_for_Graph_Transformation_Tools.pdf",
    "Generic Search Plans for Matching Advanced Graph Patterns": "Generic_Search_Plans_for_Matching_Advanced_Graph_Patterns.pdf",
    "Pattern Composition in Graph Transformation Rules": "Pattern_Composition_in_Graph_Transformation_Rules.pdf",
    "Advanced Model Transformation Language Constructs in the {VIATRA2} Framework": "Advanced_Model_Transformation_Language_Constructs_in_the__VIATRA2__Framework.pdf",
    "Benchmarking for Graph Transformation": "Benchmarking_for_Graph_Transformation.pdf"
}

def update_markdown_with_pdfs():
    # Read the current markdown file
    with open('Comprehensive-list-of-publications.md', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # For each paper with available PDF, add the PDF link
    for title, pdf_filename in PDF_MAPPING.items():
        # Check if PDF file exists
        pdf_path = f"pdfs/{pdf_filename}"
        if os.path.exists(pdf_path):
            # Create the PDF link
            pdf_link = f" [[PDF](pdfs/{pdf_filename})]"
            
            # Find the paper entry and add the PDF link
            # Look for the title in markdown link format
            title_escaped = re.escape(title)
            pattern = rf'(\*\*\[{title_escaped}\]\([^)]+\)\*\*)( - [^\n]+)'
            replacement = rf'\1{pdf_link}\2'
            
            # Apply the replacement
            new_content = re.sub(pattern, replacement, content, flags=re.MULTILINE)
            if new_content != content:
                content = new_content
                print(f"Added PDF link for: {title}")
            else:
                # Try alternative pattern matching for partial titles
                # Look for papers that might have slightly different titles
                shorter_title = title[:50]  # Use first 50 chars for matching
                shorter_escaped = re.escape(shorter_title)
                pattern2 = rf'(\*\*\[[^]]*{shorter_escaped}[^]]*\]\([^)]+\)\*\*)( - [^\n]+)'
                new_content2 = re.sub(pattern2, rf'\1{pdf_link}\2', content, flags=re.MULTILINE)
                if new_content2 != content:
                    content = new_content2
                    print(f"Added PDF link for (partial match): {title}")
                else:
                    print(f"Could not find match for: {title}")
    
    # Write the updated content back
    with open('Comprehensive-list-of-publications.md', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("\nMarkdown file updated with PDF links!")

if __name__ == "__main__":
    update_markdown_with_pdfs()