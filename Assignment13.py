def process_line(line):
    return line.upper()

def read_process_write(input_file, output_file):
    try:
        with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
            for line in infile:
                processed_line = process_line(line)
                outfile.write(processed_line)
        print(f"Data processed successfully. Results written to '{output_file}'.")
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    input_file_path = "input.txt"
    output_file_path = "output.txt"

    read_process_write(input_file_path, output_file_path)
