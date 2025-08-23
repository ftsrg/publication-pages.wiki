#!/usr/bin/env python3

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

def download_pdf(url, filename, pdfs_dir):
    """Download a PDF file using curl with -k flag"""
    filepath = os.path.join(pdfs_dir, f"{filename}.pdf")
    
    # Skip if file already exists
    if os.path.exists(filepath):
        print(f"File already exists: {filename}.pdf")
        return True
    
    # Use curl with -k to ignore certificate errors
    cmd = ['curl', '-k', '-L', '-o', filepath, '--connect-timeout', '30', '--max-time', '120', url]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=150)
        if result.returncode == 0:
            # Check if file was actually downloaded and has content
            if os.path.exists(filepath) and os.path.getsize(filepath) > 1000:  # At least 1KB
                print(f"Successfully downloaded: {filename}.pdf")
                return True
            else:
                print(f"Download failed - empty or too small file: {filename}")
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
    # Load publication data
    with open('publications_data.json', 'r', encoding='utf-8') as f:
        publications = json.load(f)
    
    # Create pdfs directory
    pdfs_dir = "pdfs"
    os.makedirs(pdfs_dir, exist_ok=True)
    
    successful_downloads = []
    failed_downloads = []
    no_pdf_available = []
    
    print(f"Processing {len(publications)} publications...")
    
    for i, pub in enumerate(publications, 1):
        print(f"\n[{i}/{len(publications)}] Processing: {pub['title'][:60]}...")
        
        pdf_found = False
        
        # Fetch the detail page to look for PDF links
        if pub.get('detail_url'):
            print(f"  Checking detail page: {pub['detail_url']}")
            detail_pdf_links = fetch_publication_detail(pub['detail_url'])
            
            if detail_pdf_links:
                print(f"  Found {len(detail_pdf_links)} PDF link(s)")
                for pdf_url in detail_pdf_links:
                    print(f"  Trying: {pdf_url}")
                    if download_pdf(pdf_url, pub['clean_filename'], pdfs_dir):
                        successful_downloads.append({
                            'title': pub['title'],
                            'authors': pub.get('authors', []),
                            'year': pub.get('year', 'unknown'),
                            'filename': f"{pub['clean_filename']}.pdf",
                            'pdf_url': pdf_url,
                            'detail_url': pub['detail_url']
                        })
                        pdf_found = True
                        break
                    else:
                        failed_downloads.append({
                            'title': pub['title'],
                            'authors': pub.get('authors', []),
                            'year': pub.get('year', 'unknown'),
                            'pdf_url': pdf_url,
                            'detail_url': pub['detail_url'],
                            'reason': 'download_failed'
                        })
            else:
                print(f"  No PDF links found on detail page")
        
        if not pdf_found:
            no_pdf_available.append({
                'title': pub['title'],
                'authors': pub.get('authors', []),
                'year': pub.get('year', 'unknown'),
                'detail_url': pub.get('detail_url'),
                'reason': 'no_pdf_links_found'
            })
        
        # Add delay to be respectful to the server
        if i % 5 == 0:  # Every 5 requests, pause for 2 seconds
            time.sleep(2)
        else:
            time.sleep(0.5)
    
    # Generate report
    report = {
        'total_publications': len(publications),
        'successful_downloads': len(successful_downloads),
        'failed_downloads': len(failed_downloads),
        'no_pdf_available': len(no_pdf_available),
        'successful_list': successful_downloads,
        'failed_list': failed_downloads,
        'no_pdf_list': no_pdf_available
    }
    
    # Save detailed results
    with open('download_report.json', 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    # Print summary
    print("\n" + "="*80)
    print("DOWNLOAD SUMMARY")
    print("="*80)
    print(f"Total publications processed: {len(publications)}")
    print(f"Successful PDF downloads: {len(successful_downloads)}")
    print(f"Failed downloads: {len(failed_downloads)}")
    print(f"No PDF available: {len(no_pdf_available)}")
    
    if successful_downloads:
        print(f"\nSUCCESSFUL DOWNLOADS ({len(successful_downloads)}):")
        for item in successful_downloads:
            authors = ', '.join(item['authors'][:2])  # Show first 2 authors
            if len(item['authors']) > 2:
                authors += ' et al.'
            print(f"  - {item['filename']}")
            print(f"    {item['title'][:60]}...")
            print(f"    {authors} ({item['year']})")
    
    if failed_downloads:
        print(f"\nFAILED DOWNLOADS ({len(failed_downloads)}):")
        for item in failed_downloads[:10]:  # Show first 10
            print(f"  - {item['title'][:60]}...")
        if len(failed_downloads) > 10:
            print(f"  ... and {len(failed_downloads) - 10} more")
    
    if no_pdf_available:
        print(f"\nNO PDF AVAILABLE ({len(no_pdf_available)}):")
        for item in no_pdf_available[:10]:  # Show first 10
            print(f"  - {item['title'][:60]}...")
        if len(no_pdf_available) > 10:
            print(f"  ... and {len(no_pdf_available) - 10} more")
    
    print(f"\nDetailed report saved to: download_report.json")
    print(f"PDFs saved to: {pdfs_dir}/")

if __name__ == "__main__":
    main()