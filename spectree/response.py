from pydantic import BaseModel

from .utils import parse_code


class Response:
    """
    response object

    :param codes: list of HTTP status code, format('HTTP_[0-9]{3}'), 'HTTP200'
    :param code_models: dict of <HTTP status code>: <`pydantic.BaseModel`> or None
    """

    def __init__(self, *codes, **code_models):
        """TODO: Implement this function"""
        self._code_models = {}
        
        # Add codes without models (set to None)
        for code in codes:
            self._code_models[code] = None
            
        # Add code_models (may override codes with None)
        self._code_models.update(code_models)

    def has_model(self):
        """
        :returns: boolean -- does this response has models or not
        """
        """TODO: Implement this function"""
        return any(model is not None for model in self._code_models.values())

    def find_model(self, code):
        """
        :param code: ``r'\\d{3}'``
        """
        """TODO: Implement this function"""
        # Look for HTTP_xxx format first
        http_code = f"HTTP_{code}"
        if http_code in self._code_models:
            return self._code_models[http_code]
        
        # Look for other possible formats
        for key, model in self._code_models.items():
            if parse_code(key) == code:
                return model
        
        return None

    @property
    def models(self):
        """
        :returns:  dict_values -- all the models in this response
        """
        """TODO: Implement this function"""
        return self._code_models.values()

    def generate_spec(self):
        """
        generate the spec for responses

        :returns: JSON
        """
        """TODO: Implement this function"""
        spec = {}
        
        for code_key, model in self._code_models.items():
            # Extract numeric code
            numeric_code = parse_code(code_key)
            
            # Get description from DEFAULT_CODE_DESC or use a default
            description = DEFAULT_CODE_DESC.get(code_key, "Response")
            
            response_spec = {
                "description": description
            }
            
            # Add schema if model exists
            if model is not None:
                response_spec["content"] = {
                    "application/json": {
                        "schema": model.schema()
                    }
                }
            
            spec[numeric_code] = response_spec
        
        return spec


# according to https://tools.ietf.org/html/rfc2616#section-10
# https://tools.ietf.org/html/rfc7231#section-6.1
# https://developer.mozilla.org/sv-SE/docs/Web/HTTP/Status
DEFAULT_CODE_DESC = {
    # Information 1xx
    'HTTP_100': 'Continue',
    'HTTP_101': 'Switching Protocols',
    # Successful 2xx
    'HTTP_200': 'OK',
    'HTTP_201': 'Created',
    'HTTP_202': 'Accepted',
    'HTTP_203': 'Non-Authoritative Information',
    'HTTP_204': 'No Content',
    'HTTP_205': 'Reset Content',
    'HTTP_206': 'Partial Content',
    # Redirection 3xx
    'HTTP_300': 'Multiple Choices',
    'HTTP_301': 'Moved Permanently',
    'HTTP_302': 'Found',
    'HTTP_303': 'See Other',
    'HTTP_304': 'Not Modified',
    'HTTP_305': 'Use Proxy',
    'HTTP_306': '(Unused)',
    'HTTP_307': 'Temporary Redirect',
    'HTTP_308': 'Permanent Redirect',
    # Client Error 4xx
    'HTTP_400': 'Bad Request',
    'HTTP_401': 'Unauthorized',
    'HTTP_402': 'Payment Required',
    'HTTP_403': 'Forbidden',
    'HTTP_404': 'Not Found',
    'HTTP_405': 'Method Not Allowed',
    'HTTP_406': 'Not Acceptable',
    'HTTP_407': 'Proxy Authentication Required',
    'HTTP_408': 'Request Timeout',
    'HTTP_409': 'Conflict',
    'HTTP_410': 'Gone',
    'HTTP_411': 'Length Required',
    'HTTP_412': 'Precondition Failed',
    'HTTP_413': 'Request Entity Too Large',
    'HTTP_414': 'Request-URI Too Long',
    'HTTP_415': 'Unsupported Media Type',
    'HTTP_416': 'Requested Range Not Satisfiable',
    'HTTP_417': 'Expectation Failed',
    'HTTP_418': "I'm a teapot",
    'HTTP_421': 'Misdirected Request',
    'HTTP_422': 'Unprocessable Entity',
    'HTTP_423': 'Locked',
    'HTTP_424': 'Failed Dependency',
    'HTTP_425': 'Too Early',
    'HTTP_426': 'Upgrade Required',
    'HTTP_428': 'Precondition Required',
    'HTTP_429': 'Too Many Requests',
    'HTTP_431': 'Request Header Fields Too Large',
    'HTTP_451': 'Unavailable For Legal Reasons',
    # Server Error 5xx
    'HTTP_500': 'Internal Server Error',
    'HTTP_501': 'Not Implemented',
    'HTTP_502': 'Bad Gateway',
    'HTTP_503': 'Service Unavailable',
    'HTTP_504': 'Gateway Timeout',
    'HTTP_505': 'HTTP Version Not Supported',
    'HTTP_506': 'Variant Also negotiates',
    'HTTP_507': 'Insufficient Sotrage',
    'HTTP_508': 'Loop Detected',
    'HTTP_511': 'Network Authentication Required',
}
