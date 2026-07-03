def count_inversions(board):

    flat=[]

    for i in range(board.k):
        for j in range(board.k):
            if board.tiles[i][j] !=0:
                flat.append(board.tiles[i][j])


    inversions=0

    for i in range(len(flat)):
        for j in range(i+1,len(flat)):

            if flat[i]> flat[j]:
                inversions+=1

    return inversions


def is_solvable(board):

    inversion_count=count_inversions(board)

    if board.k%2==1:

        return inversion_count%2==0

    else :

        blank_row_from_bottom=board.k -board.blank_row

        if blank_row_from_bottom%2==0:
             return inversion_count%2 ==1  

        else:
            return inversion_count%2==0


