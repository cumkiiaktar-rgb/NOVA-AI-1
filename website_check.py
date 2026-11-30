



from urllib.parse import urlsplit

print("=" * 35)
print("   WEBSITE SAFETY CHECKER")
print("=" * 35)

url = input("Website address: ").strip()

if not url.startswith(("http://", "https://")):
    url = "https://" + url

site = urlsplit(url)
host = site.hostname

if not host:
    print("WARNING: Invalid website address!")
else:
    print("Website:", host)

    if site.scheme != "https":
        print("WARNING: HTTPS is not enabled!")
    else:
        print("HTTPS: Enabled")

    if site.username is not None:
        print("WARNING: Suspicious address!")

    print("Remember: This is only a basic check.")
    print("It cannot guarantee a website is safe.")

print("=" * 35)

