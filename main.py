from url_validator import yeah
from ssl_checker import check_ssl
from dns_resolver import resolve_dns
import sys

url_control=input("input the url:")
clean_domain=yeah(url_control)
if not clean_domain:
    print(f"the domain {url_control} is not valid")
    sys.exit()
domain_ip=resolve_dns(clean_domain)
if not domain_ip:
    print(f"the ip address of {clean_domain} is can not be found")
    sys.exit()
print(f"the ip address of the {clean_domain} is {domain_ip}")
ssl_date=check_ssl(clean_domain)
if not ssl_date:
    print("ssl connection could not be succeed or the certificate could not be taken.")
    sys.exit()
print(f"ssl date:{ssl_date}")
print("-------------------------")
print(f"url : {url_control}")
print(f"domain : {clean_domain}")
print(f"domain_ip : {domain_ip}")
print(f"ssl_date : {ssl_date}")
