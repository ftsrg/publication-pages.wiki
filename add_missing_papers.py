#!/usr/bin/env python3
import re

def add_missing_papers():
    """Add the 7 missing papers to the comprehensive list"""
    
    # Read the current comprehensive list
    with open('Comprehensive-list-of-publications.md', 'r') as f:
        content = f.read()
    
    # Missing papers with their academic URLs (from previous work)
    missing_papers = {
        # 2015 - VIATRA 3 (already exists in current file as "VIATRA 3: A Reactive Model Transformation Platform")
        # 2013 - Validation paper (already exists in current file as "Validation of Derived Features and Well-Formedness Constraints in DSLs")  
        # 2012 - Integrating paper (already exists in current file as "Integrating Efficient Model Queries in State-of-the-Art EMF Tools")
        # 2012 - Change-driven (exists in current file as "Change-driven model transformations")
        # 2009 - CSP(M) (exists in current file as "CSP(M): Constraint Satisfaction Problem over Models")
        # 2007 - Model Transformation Language (exists in current file as "The Model Transformation Language of the VIATRA2 Framework")
        # 2006 - Advanced constructs (exists in current file as "Advanced Model Transformation Language Constructs in the VIATRA2 Framework")
    }
    
    # Check if these papers actually exist in the current file with slightly different titles
    paper_checks = [
        ("VIATRA 3: A Reactive Model Transformation Platform", "2015"),
        ("Validation of Derived Features and Well-Formedness Constraints in DSLs", "2013"),
        ("Integrating Efficient Model Queries in State-of-the-Art EMF Tools", "2012"), 
        ("Change-driven model transformations", "2012"),
        ("CSP(M): Constraint Satisfaction Problem over Models", "2009"),
        ("The Model Transformation Language of the VIATRA2 Framework", "2007"),
        ("Advanced Model Transformation Language Constructs in the VIATRA2 Framework", "2006")
    ]
    
    missing_count = 0
    found_count = 0
    
    for title, year in paper_checks:
        if title in content:
            print(f"✓ Found: {title} ({year})")
            found_count += 1
        else:
            print(f"✗ Missing: {title} ({year})")
            missing_count += 1
    
    print(f"\nSummary: {found_count} found, {missing_count} actually missing")
    
    # The issue seems to be slight title differences or URL encoding
    # Let's check for partial matches
    print("\nChecking for partial matches...")
    for title, year in paper_checks:
        # Check for partial title matches
        partial_title = title[:30]  # First 30 characters
        if partial_title in content:
            print(f"~ Partial match found for: {title}")
        else:
            print(f"! No match at all for: {title}")

if __name__ == "__main__":
    add_missing_papers()