# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # First, create an asynchronous helper function that takes a number as a parameter.
    # Next, multiply the number by two and return the result.
    # Then, go through every number in the tasks list.
    # Create one asynchronous operation for each number using the helper function.
    # Use asyncio.gather() to run all the operations concurrently.
    # Use await to wait until all the operations are completed.
    # At last, return the results as a list in the same order as the original numbers.
    async def double(n):
        return n * 2
    
    tasks = []

    for number in numbers:
        tasks.append(double(number))
    results = await asyncio.gather(*tasks)
    
    return results

print(asyncio.run(gather_doubled([1, 2, 3, 4]))) 


async def fastest(jobs):
    # First, create an asynchronous helper function that takes a label and a delay.
    # Then, use the asynchronous sleep to wait for the given delay.
    # Return the job's label after the delay.
    # Create an empty list to store the asynchronous operations.
    # Go through each label and delay pair in the jobs list.
    # Create an asynchronous operation for each job and add it to the list.
    # Use asyncio.as_completed() to run the operations concurrently and access them in completion order.
    # Finally, await the first completed operation and return its label.
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = []
        
    for label, delay in jobs:
        tasks.append(run_job(label, delay))
            
    for task in asyncio.as_completed(tasks):
        return await task

print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))


def echo_once(host, port, message):
    # First, create a TCP socket to communicate with the server.
    # Then, connect the client socket to the given host and port.
    # Convert the message from a string into bytes.
    # Send the encoded message to the server.
    # Receive up to 1024 bytes from the server.
    # Decode the received bytes back into a string.
    # Lastly, return the decoded message.

    with socket.socket() as client:
        client.connect((host, port))
        client.sendall(message.encode())
        reply = client.recv(1024)
        return reply.decode()
    


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
