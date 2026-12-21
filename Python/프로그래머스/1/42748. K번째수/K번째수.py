def solution(array, commands):
    answer = []
    for now in commands:
        i = now[0]
        j = now[1]
        k = now[2]
        cropped = array[i-1:j]
        cropped = sorted(cropped)
        answer.append(cropped[k-1])
    return answer