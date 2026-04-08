#!/usr/bin/env python3

# requires packages
# python-requests
# python-beautifulsoup4
# python-appdirs

import argparse

parser = argparse.ArgumentParser(
        description="Pull information from cantoneseclass101.com",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter)
parser.add_argument(
        "-t", "--type", type=int,
        help="0 for Chinese, 1 for English, 2 for Romanization")
parser.add_argument(
        "-x", "--example", type=int, default=0,
        help="Choose an example sentence")

args = parser.parse_args()

import sys
import subprocess

def download_html():
    url = 'https://cantoneseclass101.com/cantonese-phrases'
    subprocess.check_call(['wget', '-O', file_name, url])

if __name__ == "__main__":    

    import os.path
    from appdirs import user_cache_dir
    from datetime import date
    
    from bs4 import BeautifulSoup
    import re

    cache_dir = user_cache_dir("cantowotd/")
    file_name = cache_dir + str(date.today()) + ".html"

    if not os.path.exists(cache_dir):
        os.makedirs(cache_dir)

    if not os.path.exists(file_name):
        download_html()

    file = open(file_name,'r')
    html = file.read()

    soup = BeautifulSoup(html, "html.parser")
    chinese_elements = soup.find_all("div", class_="r101-wotd-widget__word")
    english_elements = soup.find_all("div", class_="r101-wotd-widget__english")
    romanization_elements = soup.find_all("div", class_="r101-wotd-widget__additional-field romanization")
    audio_elements = soup.find_all("div", class_="r101-wotd-widget__audio")
    examples = []

    for (chinese, english, romanization, audio) in zip(chinese_elements, english_elements, romanization_elements, audio_elements):
        chinese = re.sub("<.*?>", "", str(chinese)).strip()
        english = re.sub("<.*?>", "", str(english)).strip()
        romanization = re.sub("<.*?>", "", str(romanization)).strip()
        audio = audio["data-audio"]
        examples.append([chinese, english, romanization, audio])

    if args.type == None:
        for line in examples:
            print(line)
    else:
        print(examples[args.example][args.type])
