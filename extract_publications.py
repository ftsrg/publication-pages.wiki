#!/usr/bin/env python3

import os
import re
import json
import subprocess
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
import urllib.request
import time
import ssl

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
        with urllib.request.urlopen(req, context=ssl_context, timeout=10) as response:
            content = response.read().decode('utf-8')
            
            parser = PDFLinkParser(detail_url)
            parser.feed(content)
            
            return parser.pdf_links
    except Exception as e:
        print(f"Error fetching {detail_url}: {e}")
        return []

def download_pdf(url, filename, pdfs_dir):
    """Download a PDF file using curl with -k flag"""
    filepath = os.path.join(pdfs_dir, f"{filename}.pdf")
    
    # Use curl with -k to ignore certificate errors
    cmd = ['curl', '-k', '-L', '-o', filepath, url]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if result.returncode == 0:
            # Check if file was actually downloaded and has content
            if os.path.exists(filepath) and os.path.getsize(filepath) > 0:
                print(f"Successfully downloaded: {filename}.pdf")
                return True
            else:
                print(f"Download failed - empty file: {filename}")
                if os.path.exists(filepath):
                    os.remove(filepath)
                return False
        else:
            print(f"Curl failed for {filename}: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print(f"Download timeout for {filename}")
        return False
    except Exception as e:
        print(f"Download error for {filename}: {e}")
        return False

def main():
    # Create pdfs directory if it doesn't exist
    pdfs_dir = "pdfs"
    os.makedirs(pdfs_dir, exist_ok=True)
    
    all_publications = []
    successful_downloads = []
    failed_downloads = []
    no_pdf_available = []
    
    # Parse all bibliography pages
    for i in range(1, 10):  # bibliography_page1.html through bibliography_page9.html
        file_path = f"bibliography_page{i}.html"
        if os.path.exists(file_path):
            print(f"Parsing {file_path}...")
            publications = parse_bibliography_page(file_path)
            all_publications.extend(publications)
            print(f"Found {len(publications)} publications in {file_path}")
    
    print(f"\nTotal publications found: {len(all_publications)}")
    
    # Process each publication
    for i, pub in enumerate(all_publications, 1):
        print(f"\n[{i}/{len(all_publications)}] Processing: {pub['title'][:60]}...")
        
        pdf_found = False
        
        # First, check if there are direct PDF links in the bibliography entry
        if pub['pdf_links']:
            for pdf_url in pub['pdf_links']:
                print(f"Trying direct PDF link: {pdf_url}")
                if download_pdf(pdf_url, pub['clean_filename'], pdfs_dir):
                    successful_downloads.append({
                        'title': pub['title'],
                        'authors': pub.get('authors', []),
                        'year': pub.get('year', 'unknown'),
                        'filename': f"{pub['clean_filename']}.pdf",
                        'pdf_url': pdf_url
                    })
                    pdf_found = True
                    break
        
        # If no direct PDF links, try to fetch the detail page
        if not pdf_found and pub.get('detail_url'):
            print(f"Checking detail page: {pub['detail_url']}")
            detail_pdf_links = fetch_publication_detail(pub['detail_url'])
            
            if detail_pdf_links:
                for pdf_url in detail_pdf_links:
                    print(f"Trying PDF from detail page: {pdf_url}")
                    if download_pdf(pdf_url, pub['clean_filename'], pdfs_dir):
                        successful_downloads.append({
                            'title': pub['title'],
                            'authors': pub.get('authors', []),
                            'year': pub.get('year', 'unknown'),
                            'filename': f"{pub['clean_filename']}.pdf",
                            'pdf_url': pdf_url
                        })
                        pdf_found = True
                        break
        
        if not pdf_found:
            no_pdf_available.append({
                'title': pub['title'],
                'authors': pub.get('authors', []),
                'year': pub.get('year', 'unknown'),
                'detail_url': pub.get('detail_url')
            })
        
        # Add a small delay to be respectful to the server
        time.sleep(1)
    
    # Generate report
    report = {
        'total_publications': len(all_publications),
        'successful_downloads': len(successful_downloads),
        'failed_downloads': len(failed_downloads),
        'no_pdf_available': len(no_pdf_available),
        'successful_list': successful_downloads,
        'no_pdf_list': no_pdf_available
    }
    
    # Save detailed results
    with open('download_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    # Print summary
    print("\n" + "="*80)
    print("DOWNLOAD SUMMARY")
    print("="*80)
    print(f"Total publications processed: {len(all_publications)}")
    print(f"Successful PDF downloads: {len(successful_downloads)}")
    print(f"No PDF available: {len(no_pdf_available)}")
    
    if successful_downloads:
        print(f"\nSUCCESSFUL DOWNLOADS:")
        for item in successful_downloads:
            print(f"  - {item['filename']}: {item['title'][:60]}...")
    
    if no_pdf_available:
        print(f"\nNO PDF AVAILABLE:")
        for item in no_pdf_available[:10]:  # Show first 10
            print(f"  - {item['title'][:60]}...")
        if len(no_pdf_available) > 10:
            print(f"  ... and {len(no_pdf_available) - 10} more")
    
    print(f"\nDetailed report saved to: download_report.json")

if __name__ == "__main__":
    main()