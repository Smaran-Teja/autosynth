def LempelZivWelchDecompression(inputString):
    # Initialize dictionary with default 5-bit binary encodings for A-Z
    dictionary = CreateBinaryToASCIInitialDictionary()
    currentIndex = 27  # Starting index for new entries in the dictionary, after the 26 letters
    current_bit_length = 5  # Initial bit length
    pos = 0  # Current position in the input string
    result = ""

    # This keeps track of the last sequence decoded to build the next entry
    last_sequence = ''

    while pos < len(inputString):
        # Ensure our dictionary is up-to-date
        while BinaryAtCapacity(dictionary):
            current_bit_length += 1

        # Find the current code that matches in the dictionary
        end_pos = pos + current_bit_length
        while end_pos <= len(inputString) and inputString[pos:end_pos] not in dictionary:
            end_pos += 1

        if end_pos > len(inputString):
            break  # If no matching code can be found, exit the while loop

        current_code = inputString[pos:end_pos]
        current_char = dictionary[current_code]
        result += current_char
        pos = end_pos

        # Prepare the next dictionary entry if possible
        if last_sequence:
            # Combine the last character decoded with the new character decoded
            next_index_binary = ConvertToBinary(currentIndex, current_bit_length)
            next_entry = last_sequence + current_char[0]
            if next_index_binary not in dictionary:  # Check to ensure we don't overwrite entries
                dictionary[next_index_binary] = next_entry
                currentIndex += 1

        last_sequence = current_char  # Update last_sequence for the next round

    return result