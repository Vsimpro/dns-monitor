import pprint


class Domain:
    def __str__( self ): return str(pprint.pformat({ self.domain : self.data }))
    def __init__( self, domain : str ):
        self.domain = domain
        
        self.data = {
            # record_type : field 
        }
        
    
    #
    #   Interface
    #
    def store_data( self, data ): 
        """
        Stores the DNS data in format { record_type : field }
        
        Params:
            data (dict):
                The DNS records
        """
        self.data = self._parse_data( data )
        
        
    def diff( self, record_type : str, fields : list ) -> bool:
        """
        Note that diff() does not store the value. Run store_data() after checks.
        
        Params:
            record_type (str):
                The DNS record type, ex. A, AAA, CNAME ...
                
            fields (list):
                The DNS record fields, ex. ["::1", "127.0.0.1", ...]

        Returns:
            bool:
                Whether or not the DNS record has changed since last time it was seen.
        """
        # Record not seen yet
        if record_type not in self.data:
            return True
        
        # Field has changed for this record
        if self.data[ record_type ] != fields:
            return 1
        
        # Record is still the same
        return False
        
        
    def diff_all( self, data ) -> dict:
        """
        Note that diff_all() does not store the value. Run store_data() after checks.
        
        Params:
            data (dict): 
            Either:
                - { record_type : field }
                - { domain : { record_type : field } }
        
        Returns:
            dict:
                Mapping of record_type to boolean, indicating a diff
        """
        
        records      : dict = {}
        record_diffs : dict = {}    

        records = self._parse_data( data )

        # Check diffs one by one & store the bools
        for record_type in records:
            fields = records[ record_type ]
            
            record_diffs[ record_type ] = self.diff( record_type, fields )
            
        return record_diffs
    
    
    #
    #   Implementation
    #
    def _parse_data( self, data ) -> dict | None:
        records = data
        
        # If data is passed as { domain : {} }, parse away the domain.
        records = [key for key in data]
        if len( records ) == 1:
            _domain = records[0]
            records = data[ _domain ]

        return records