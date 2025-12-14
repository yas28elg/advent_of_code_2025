from typing import List

DIAL_SIZE = 100
START_POSITION = 50 


def count_zero_pos(sequence: List[str])->int:
    position = START_POSITION
    password = 0

    for element in sequence:
        if not element:
            continue

        direction = element[0]

        try:
            ticks = int(element[1:])
        except ValueError:
            raise  ValueError(f"Unexpected ticks: {element[1:]}")

        if  direction == 'R':
            sign = 1
        elif direction == 'L':
            sign = -1
        else:
            raise ValueError(f"Unexpected direction: {direction}")

        position += sign*(ticks % DIAL_SIZE)
        
        # if position>99:
        #     X-=DIAL_SIZE
        # if position<0:
        #     X+=DIAL_SIZE
        position = position % DIAL_SIZE

        if position==0:
            password +=1
    return password

if __name__ == "__main__":
    with open("input.txt", "r") as f:
        sequence = f.read().splitlines()
    password = count_zero_pos(sequence)
    print("The password is:", password)