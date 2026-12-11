import ssl
import socket

def check_ssl(domain):
    
    try:
        yumusak_g=socket.create_connection((domain,443),timeout=6)
        with ssl.create_default_context().wrap_socket(yumusak_g,server_hostname=domain) as vik:
            certf=vik.getpeercert()
            return certf.get("notAfter") #sertf. bitiş 
    except (ssl.SSLError,socket.timeout,OSError):
        return None