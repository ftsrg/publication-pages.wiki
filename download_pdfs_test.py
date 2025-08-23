#!/usr/bin/env python3

# Test version - only process first 5 publications

import json
import os
import re
import subprocess
import time
import urllib.request
import ssl
from html.parser import HTMLParser
from urllib.parse import urljoin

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

class PDFLinkParser(HTMLParser):
    """Parser to find PDF links in HTML content"""
    
    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.pdf_links = []
        self.current_link_href = None
        self.current_text = ""
    
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            attr_dict = dict(attrs)
            self.current_link_href = attr_dict.get('href')
            self.current_text = ""
    
    def handle_endtag(self, tag):
        if tag == 'a' and self.current_link_href:
            text = self.current_text.lower()
            href = self.current_link_href
            
            # Check various patterns for PDF links
            if (href and (href.endswith('.pdf') or 
                         'pdf' in text or 
                         'download' in text or 
                         'full text' in text or
                         '/sites/default/files/' in href)):
                full_url = urljoin(self.base_url, href)
                if full_url not in self.pdf_links:
                    self.pdf_links.append(full_url)
            
            self.current_link_href = None
            self.current_text = ""
    
    def handle_data(self, data):
        if self.current_link_href:
            self.current_text += data

def fetch_publication_detail(detail_url):
    """Fetch publication detail page to look for PDF links"""
    try:
        # Create SSL context that doesn't verify certificates
        ssl_context = ssl.create_default_context()
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE
        
        req = urllib.request.Request(detail_url)
        # Add user agent to avoid being blocked
        req.add_header('User-Agent', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36')
        
        with urllib.request.urlopen(req, context=ssl_context, timeout=10) as response:
            content = response.read().decode('utf-8')
            
            parser = PDFLinkParser(detail_url)
            parser.feed(content)
            
            return parser.pdf_links
    except Exception as e:
        print(f"Error fetching {detail_url}: {e}")
        return []

def main():
    # Load publication data
    with open('publications_data.json', 'r', encoding='utf-8') as f:
        publications = json.load(f)
    
    # Test with first 5 publications only
    test_publications = publications[:5]
    
    print(f"Testing with first {len(test_publications)} publications...")
    
    for i, pub in enumerate(test_publications, 1):
        print(f"\n[{i}/{len(test_publications)}] Processing: {pub['title'][:60]}...")
        
        # Fetch the detail page to look for PDF links
        if pub.get('detail_url'):
            print(f"  Detail URL: {pub['detail_url']}")
            detail_pdf_links = fetch_publication_detail(pub['detail_url'])
            
            if detail_pdf_links:
                print(f"  Found {len(detail_pdf_links)} PDF link(s):")
                for pdf_url in detail_pdf_links:
                    print(f"    - {pdf_url}")
            else:
                print(f"  No PDF links found on detail page")
        
        # Add delay
        time.sleep(1)

if __name__ == "__main__":
    main()