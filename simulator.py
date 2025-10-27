# Assignment-2-Part4

def main():
    accumulator = 0
    try:
        with open('/host/Assignment2/comp4651-25fall-assignment-2/guest_program.txt', 'r') as f:
            for line in f:
                instruction = line.strip()
                sections = instruction.split()
                command = sections[0]

                if command == 'add':
                    value = int(sections[1])
                    print("[Guest] Executing: {0}".format(instruction))
                    accumulator += value

                elif command == 'print':
                    print("[Guest] Executing: {0}".format(instruction))
                    print("Accumulator value: {0}".format(accumulator))

                elif command == 'scan_disk':
                    print("[VMM] Trapped privileged instruction 'scan_disk', emulating...")

                elif command == 'halt':
                    print("[VMM] Trapped privileged instruction 'halt'. Halting guest.")
                    break

                else:
                    print("[VMM] Error: Unknown instruction '{0}'".format(instruction))
                    break
    except Exception as e:
        print("Error: {0}".format(e))
        return 1
    return 0

if __name__ == '__main__':
    exit(main())
