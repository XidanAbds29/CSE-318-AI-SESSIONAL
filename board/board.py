class Board:

    def __init__(self,tiles,k):

        self.k=k
        self.tiles=tuple(tuple(row) for row in tiles)
        self.blank_row=-1
        self.blank_col=-1

        for i in range(k):
            for j in range(k):
                if self.tiles[i][j]==0:
                    self.blank_row=i
                    self.blank_col=j

    def get_neighbors(self):

        neighbors=[]

        directions=[(-1,0),(1,0),(0,1),(0,-1)]

        for dr,dc in directions:
            new_row=self.blank_row+dr
            new_col=self.blank_col+dc

            if 0 <= new_row < self.k and 0 <= new_col < self.k:
                new_tiles=[list(row) for row in self.tiles]
                new_tiles[self.blank_row][self.blank_col]=new_tiles[new_row][new_col]
                new_tiles[new_row][new_col]=0
                neighbors.append(Board(new_tiles,self.k))

        return neighbors

    def is_goal(self):

        count=1
        for i in range(self.k):
            for j in range(self.k):
                if i == self.k-1 and j == self.k-1:
                    if self.tiles[i][j] != 0:
                        return False
                else:
                    if self.tiles[i][j] != count:
                        return False
                    count+=1
        return True

    def __eq__(self,other):

        return self.tiles==other.tiles

    def __hash__(self):
        return hash(self.tiles)

    def __str__(self):

        result=""
        for row in self.tiles:
            line=""
            for val in row:
                if val==0:
                    line+="  "
                else:
                    line+=str(val)+" "
            result+=line.strip()+"\n"

        return result.strip()
