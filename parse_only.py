#!/usr/bin/env python3

import os
import re
import json
from html.parser import HTMLParser
from urllib.parse import urljoin

# Base URL for the site
BASE_URL = "https://inf.mit.bme.hu"

def clean_filename(title):
    """Clean title to create a valid filename"""
    # Remove HTML entities and tags
    clean_title = re.sub(r'<[^>]+>', '', title)
    clean_title = re.sub(r'&[^;]+;', '', clean_title)
    # Replace special characters with underscores
    clean_title = re.sub(r'[^\w\s-]', '_', clean_title)
    # Replace spaces with underscores and limit length
    clean_title = re.sub(r'\s+', '_', clean_title)
    # Limit to 80 characters
    clean_title = clean_title[:80]
    # Remove trailing underscores
    clean_title = clean_title.rstrip('_')
    return clean_title

class BibliographyParser(HTMLParser):
    """Custom HTML parser for bibliography entries"""
    
    def __init__(self):
        super().__init__()
        self.publications = []
        self.current_pub = {}
        self.in_biblio_entry = False
        self.in_title = False
        self.in_authors = False
        self.current_tag_class = None
        self.current_link_href = None
        self.current_text = ""
        
    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        
        if tag == 'div' and attr_dict.get('class') == 'biblio-entry':
            self.in_biblio_entry = True
            self.current_pub = {'pdf_links': [], 'authors': []}
        
        elif self.in_biblio_entry:
            if tag == 'span':
                self.current_tag_class = attr_dict.get('class', '')
                if 'biblio-title-vancouver' in self.current_tag_class:
                    self.in_title = True
                elif 'biblio-authors' in self.current_tag_class:
                    self.in_authors = True
            
            elif tag == 'a' and 'href' in attr_dict:
                self.current_link_href = attr_dict['href']
    
    def handle_endtag(self, tag):
        if tag == 'div' and self.in_biblio_entry:
            # End of biblio entry
            if self.current_pub.get('title'):
                # Extract year from accumulated text
                year_match = re.search(r'\b(19|20)\d{2}\b', self.current_text)
                if year_match:
                    self.current_pub['year'] = year_match.group(0)
                
                self.current_pub['clean_filename'] = clean_filename(self.current_pub['title'])
                self.publications.append(self.current_pub.copy())
            
            self.in_biblio_entry = False
            self.current_pub = {}
            self.current_text = ""
        
        elif tag == 'span':
            self.in_title = False
            self.in_authors = False
            self.current_tag_class = None
        
        elif tag == 'a':
            self.current_link_href = None
    
    def handle_data(self, data):
        data = data.strip()
        if not data:
            return
        
        self.current_text += data + " "
        
        if self.in_biblio_entry:
            if self.in_title and self.current_link_href:
                # This is a title link
                self.current_pub['title'] = data
                self.current_pub['detail_url'] = urljoin(BASE_URL, self.current_link_href)
            elif self.in_title and not self.current_pub.get('title'):
                # Title without link
                self.current_pub['title'] = data
            elif self.in_authors and self.current_link_href:
                # Author link
                self.current_pub['authors'].append(data)
            elif self.current_link_href:
                # Check for PDF links
                if (self.current_link_href.endswith('.pdf') or 
                    'pdf' in data.lower() or 
                    'download' in data.lower() or 
                    'full text' in data.lower()):
                    pdf_url = urljoin(BASE_URL, self.current_link_href)
                    if pdf_url not in self.current_pub['pdf_links']:
                        self.current_pub['pdf_links'].append(pdf_url)

def parse_bibliography_page(file_path):
    """Parse a bibliography HTML page and extract publication info"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    parser = BibliographyParser()
    parser.feed(content)
    
    return parser.publications

def main():
    all_publications = []
    
    # Parse all bibliography pages
    for i in range(1, 10):  # bibliography_page1.html through bibliography_page9.html
        file_path = f"bibliography_page{i}.html"
        if os.path.exists(file_path):
            print(f"Parsing {file_path}...")
            publications = parse_bibliography_page(file_path)
            all_publications.extend(publications)
            print(f"Found {len(publications)} publications in {file_path}")
    
    print(f"\nTotal publications found: {len(all_publications)}")
    
    # Count publications with potential PDF links
    with_pdf_links = [pub for pub in all_publications if pub.get('pdf_links')]
    print(f"Publications with potential PDF links: {len(with_pdf_links)}")
    
    # Save all publication data
    with open('publications_data.json', 'w', encoding='utf-8') as f:
        json.dump(all_publications, f, indent=2, ensure_ascii=False)
    
    # Print some examples
    print("\nSample publications:")
    for i, pub in enumerate(all_publications[:5], 1):
        print(f"\n{i}. Title: {pub['title']}")
        print(f"   Authors: {', '.join(pub.get('authors', []))}")
        print(f"   Year: {pub.get('year', 'unknown')}")
        print(f"   Detail URL: {pub.get('detail_url', 'none')}")
        print(f"   PDF Links: {pub.get('pdf_links', [])}")
        print(f"   Clean filename: {pub['clean_filename']}")
    
    if with_pdf_links:
        print(f"\nPublications with PDF links:")
        for pub in with_pdf_links:
            print(f"- {pub['title']}")
            for link in pub['pdf_links']:
                print(f"  PDF: {link}")
    
    print(f"\nAll publication data saved to: publications_data.json")

if __name__ == "__main__":
    main()