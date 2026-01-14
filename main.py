import argparse, dns.resolver

from objects.domain import Domain



def get_dns( domain : str, record_type : str ):
    try:    answers = dns.resolver.resolve( domain, record_type, lifetime = 5 )
    
    #
    #   Acceptable exceptions:
    #
    except dns.resolver.NoAnswer:
        return None
        
    except dns.resolver.Timeout:
        return None

    return [ record.to_text() for record in answers ]
    
    
def main( domain ):
    _domain      = Domain( domain ) 
    
    data               = { domain : {} }
    interesting_fields = ["A", "AAAA", "CNAME", "MX", "NS", "SOA", "TXT"]
    
    for field in interesting_fields:
        data[ domain ][ field ] = get_dns( domain, field )
    
    print( _domain.diff_all( data )) # debug print
    _domain.store_data( data )
    print( _domain.diff_all( data )) # debug print
        
    
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("domain", help="The domain")
    
    args = parser.parse_args()

    main( args.domain )