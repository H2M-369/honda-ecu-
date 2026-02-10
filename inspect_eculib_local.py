
import inspect
import eculib
from eculib import KlineAdapter

print(f"eculib location: {eculib.__file__}")
print(f"KlineAdapter init signature: {inspect.signature(KlineAdapter.__init__)}")
