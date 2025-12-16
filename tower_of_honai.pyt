def hanoi(n, source, target, auxilliary): 
    if n== 1: 
        print(f"Move disk 1 from {source} to {target}") 
        return 
    hanoi(n-1,source,auxilliary,target) 
     
    print(f"Move disk {n} from {source} to {target}") 
     
    hanoi(n-1,auxilliary,target,source) 
     
hanoi(3,'A','C','B')