test_string = "Hello, World!"

print("Original string:", test_string)

# list methods are no accessible for strings
# test_string.append("!")  # This will raise an AttributeError

# Convert the string to a bytearray
byte_array = bytearray(b"test_string")
print("Bytearray:", byte_array)
print("Bytearray as string:", byte_array.decode('utf-8'))

# Modify the bytearray
byte_array.append(33)  # Append '!' character (ASCII value 33)
print("Modified bytearray:", byte_array)
print("Bytearray as string:", byte_array.decode('utf-8'))

# replace substring in bytearray.  whats the issue ?
byte_array.replace(b"test", b"example")
print("Replaced bytearray:", byte_array)
print("Replaced bytearray as string:", byte_array.decode('utf-8'))

# The issue with the replace method is that it does not modify the bytearray in place.
# Instead, it returns a new bytearray with the replacements. To fix this, we need to assign the result back to the byte_array variable.
byte_array = byte_array.replace(b"test", b"example")
print("Replaced bytearray:", byte_array)
print("Replaced bytearray as string:", byte_array.decode('utf-8'))