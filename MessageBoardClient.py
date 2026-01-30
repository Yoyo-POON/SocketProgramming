import socket
# import time #Please uncomment this if SENDING_COOLDOWN is used

BUFFER_SIZE = 4096 # please change if appropriate
# SENDING_COOLDOWN = 0.3 #Please uncomment this variable if appropriate; Please change the value if appropriate


class TCP_connection:
    def __init__(self, SERVER_IP, SERVER_PORT):
        self.SERVER = SERVER_IP
        self.PORT = SERVER_PORT
        self.clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def send_message(self, message): #function for sending message
        """
        This function is for sending message to the server.

        Parameters:
        param1 (str): message

        Returns: None
        """
        self.clientSocket.send(message.strip().encode('UTF-8'))
        # time.sleep(SENDING_COOLDOWN) #Please uncomment this line if you have set the cooldown time
        return None

    def recv_message(self): #function for receiving message
        """
        This function is for receiving message from the server.

        Parameters:None

        Returns: received message
        """
        post_msg = self.clientSocket.recv(BUFFER_SIZE).decode('utf-8')
        return post_msg

    def Post(self): #function for the command POST
        """
        This function is for posting message to the server.
        Continue accepting the user input until entering a line that consists only of a "#".

        Parameters:None

        Returns: None
        """
        while True:
            msg = input('Input some sentence or "#" to finish posting message:\nclient: ').strip()
            self.send_message(msg)
            if msg == '#':
                response = self.recv_message()
                break
        print('server: ' + response)
        return None

    def Get(self): #function for the command GET
        """
        This function is for getting message from the server.
        The server will send its all previously received messages and the associated message IDs (by the server) and their received times.

        Parameters:None

        Returns: None
        """
        while True:
            data = self.recv_message()
            print('server: ' + data)
            if data == '#':
                break
        return None

    def Delete(self): #function for the command DELETE
        """
        To remove any message in the server with the  messageID, which messageID can get from 'GET' command.
        Continue accepting the user input until entering a line that consists only of a "#".

        Parameters:None

        Returns: None
        """
        while True:
            message_id = input('Enter the message ID(s) to delete or "#" to finish deleting message.\nclient: ').strip()
            self.send_message(message_id)
            if message_id == '#':
                response = self.recv_message()
                break
        print('server: ' + response)
        return None

    def Quit(self): #function for the command QUIT
        """
        To inform the server to close the current session.
        Parameters:None

        Returns: None
        """
        response = self.recv_message()
        print('server: ' + response)
        self.clientSocket.close()
        print("Closed connection.")
        return None




    def run(self): #main body
        self.clientSocket.connect((SERVER, PORT))
        print("Connected to the server")

        while True:
            command = input("Enter command (POST, GET, DELETE, QUIT):\nclient: ").strip().upper()
            self.clientSocket.send(command.encode('UTF-8'))

            if command == 'POST':
                self.Post()
                continue

            elif command == 'GET':
                self.Get()
                continue

            elif command == 'DELETE':
                self.Delete()
                continue

            elif command == 'QUIT':
                self.Quit()
                break

            else:  # handle error
                response = self.recv_message()
                print('server: ' + response)
                continue


if __name__ == '__main__':
    SERVER = input('Please input server IP:')
    PORT = int(input('Please input server port:'))
    name = TCP_connection(SERVER, PORT)
    name.run()
