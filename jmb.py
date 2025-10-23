import os
import struct

class Jmb:
    #some font file from killer7
    def _init_(self):
        self.clear()

    def clear(self):
        self.lines = 0
        self.letters = 0
        self.chars_ptr = 0
        self.unk_ptr = 0
        self.dds_ptr = 0
        self.dds = b''
        self.fsize = 0
        self.path = ''
        self.unkbytes1 = b''
        self.unkbytes2 = b''
        self.unkbytes3 = b''
        
    def read(self, path:str):
        #reads from filepath jmb file
        self.path = path
        if not os.path.isfile(self.path):
            raise ValueError(f'File {self.path} not found!')
        with open(self.path, 'rb') as self.f:
            self.f = self.f.read()
            self.lines, self.letters, self.chars_ptr, self.unk_ptr, self.dds_ptr, self.fsize = struct.unpack('HHIIII', self.f[:20])
            self.unkbytes1 = self.f[self.chars_ptr:self.unk_ptr]
            self.unkbytes2 = self.f[self.unk_ptr:self.dds_ptr]
            self.unkbytes3 = self.f[self.dds_ptr:self.dds_ptr+72]
            self.dds = self.f[self.dds_ptr+72:self.fsize]
            print(f'Lines: {self.lines}')
            print(f'Letters: {self.letters}')

def main():
    while True:
        fname = input('Path to jmb: ')
        jmb = Jmb()
        jmb.read(fname)
        with open(fname.replace('jmb', 'dds'), 'wb') as f:
            f.write(jmb.dds)

if __name__ == '__main__':
    main()
