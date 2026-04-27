try:
    import flask
    print("✅ Flask OK")
except:
    print("❌ Flask MISSING")

try:
    import requests
    print("✅ Requests OK") 
except:
    print("❌ Requests MISSING")

try:
    from bs4 import BeautifulSoup
    print("✅ BeautifulSoup OK")
except:
    print("❌ BeautifulSoup MISSING")

try:
    import sklearn
    print("✅ Scikit-learn OK")
except:
    print("❌ Scikit-learn MISSING")

try:
    import numpy
    print("✅ Numpy OK")
except:
    print("❌ Numpy MISSING")

try:
    import pandas
    print("✅ Pandas OK")
except:
    print("❌ Pandas MISSING")

try:
    import nltk
    print("✅ NLTK OK")
except:
    print("❌ NLTK MISSING")

print("\n🎉 SUMMARY: Check above!")