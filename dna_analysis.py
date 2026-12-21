def analyze_dna(DNA, colors,colors_2,colors_3):
    gc_line_color = colors_3[0]
    cpg_line_color = colors_3[1]
    reference_color = colors_3[2]
    print('Original DNA =',DNA)
    print(type(DNA))
    count_A = DNA.count("A")
    print('A:',count_A)
    count_T = DNA.count("T")
    print('T:',count_T)
    count_G = DNA.count("G")
    print('G:',count_G)
    count_C = DNA.count("C")
    print('C:',count_C)
#prints the individual A,T,G,C counts
    Total_length = len(DNA)
    print('P = (A+T+G+C)=',Total_length)
    AT_count = count_A + count_T
    print('AT_count =(A+T)=',AT_count)
#gives the A+T value
    GC_count = count_G + count_C
    print('GC_count =(G+C) = ',GC_count)
#gives the G+C value
    A_PERCENTAGE = ((count_A/Total_length)*100)
    print('A% =',A_PERCENTAGE)
    T_PERCENTAGE = ((count_T/Total_length)*100)
    print('T% =',T_PERCENTAGE)
    G_PERCENTAGE = ((count_G/Total_length)*100)
    print('G% =',G_PERCENTAGE)
    C_PERCENTAGE = ((count_C/Total_length)*100)
    print('C% =',C_PERCENTAGE)
#gives the individual percentage ofA,T,G,C
    GC_PERCENTAGE = ((GC_count/Total_length)*100)
    print('GC% =',GC_PERCENTAGE)
#gives the GC%
    AT_PERCENTAGE = ((AT_count/Total_length)*100)
    print('AT% =',AT_PERCENTAGE)
#gives the AT%

#count CpG sites
    CpG_count = DNA.count("CG")
    print("CpG sites =", CpG_count)

#create a 200bp slidling window
    window_size = 200
    step_size = 10

    CpG_island_found = False

    CpG_island_regions = []

    for i in range(0, len(DNA) - window_size + 1, step_size):
        window = DNA[i:i + window_size]
    
        CpG_count = window.count("CG")
    
        G_count = window.count("G")
        C_count = window.count("C")
    
        GC_count = G_count + C_count
    
        GC_percentage = (GC_count / len(window)) * 100
    
        if C_count > 0 and G_count > 0:
       
            OE_ratio = (CpG_count * len(window)) / (C_count * G_count)
            print("Observed/Expected CpG ratio:", round(OE_ratio, 2))
        
            if GC_percentage > 50 and OE_ratio > 0.6:
                CpG_island_regions.append((i + 1, i+ window_size))
                CpG_island_found = True
                print("Potential CpG island detected!")
    
        print("GC percentage:",round(GC_percentage, 2), "%")
    
        print("Position:", i + 1, "-", i + window_size)
        print("CpG sites:", CpG_count)

    merged_regions = []

    for start, end in CpG_island_regions:
        if not merged_regions:
            merged_regions.append((start, end))    
        else:
            last_start, last_end =merged_regions[-1]
            if start <= last_end:
                if end > last_end:
                    merged_regions[-1] =(last_start, end)
            else:
                merged_regions.append((start,end))
    
    if CpG_island_found == False:
        print("No potential CpG island detected!")
    else:
        print("Potential CpG island region found.")

    print("Merged regions:",merged_regions)

# graph formation
    import matplotlib.pyplot as plt
# A,T,G,C graph formation(1st graph)
    fig1, ax1 = plt.subplots(figsize=(3,3))
    ax1.pie([count_A, count_T, count_G, count_C],
            labels=["A", "T", "G", "C"],
            autopct="%1.1f%%",
            colors=colors)

    plt.title("DNA Nucleotide Composition")
    
# AT and GC graph(2nd graph)
    fig2, ax2 = plt.subplots(figsize=(3,3))
    ax2.pie([AT_PERCENTAGE, GC_PERCENTAGE],
            labels=["AT", "GC"],
            autopct="%1.1f%%",
            colors=colors_2)

    plt.title("AT vs GC Content")
    
# GC content sliding window graph(3rd graph)
    CpG_counts = []
    GC_positions = []
    GC_percentages = []

    GC_window_size = 100
    GC_step_size = 10

    for i in range(0, len(DNA) - GC_window_size + 1, GC_step_size):
        window = DNA[i:i + GC_window_size]
    
        G_count = window.count("G")
        C_count = window.count("C")
    
        GC_count = G_count + C_count
        GC_percentage = (GC_count / len(window)) *100
    
        GC_positions.append(i + 1)
        GC_percentages.append(GC_percentage)
        CpG_counts.append(window.count("CG"))

    print("Number of positions:",len(GC_positions))
    print("Number of percentages:",len(GC_percentages))
 
    fig3, ax1 = plt.subplots(figsize=(8,4))

#GC content (left axix- blue)
    ax1.plot(GC_positions, GC_percentages, color=gc_line_color, label="GC Content (%)")

    ax1.set_xlabel("DNA Sequence Position (bp)")
    ax1.set_ylabel("GC Content (%)", color="blue")
    ax1.axhline(y=50, color=reference_color, linestyle="--", label="50% GC")

#CpG concentration line(right axis - red)
    ax2 = ax1.twinx()

    ax2.plot(GC_positions, CpG_counts, color=cpg_line_color, label="CpG Count")

    ax2.set_ylabel("CpG Sites per 100 bp", color="red")

    plt.title("GC Content and CpG Distribution")
    ax1.legend(loc="upper right")
    
    return{
        "Total_length": Total_length,
        "count_A": count_A,
        "count_T": count_T,
        "count_G": count_G,
        "count_C": count_C,
        "A_PERCENTAGE": A_PERCENTAGE,
        "T_PERCENTAGE": T_PERCENTAGE,
        "G_PERCENTAGE": G_PERCENTAGE,
        "C_PERCENTAGE": C_PERCENTAGE,
        "AT_PERCENTAGE": AT_PERCENTAGE,
        "GC_PERCENTAGE": GC_PERCENTAGE,
        "CpG_counts": CpG_count,
        "merged_regions": merged_regions,
        "fig1": fig1,
        "fig2": fig2,
        "fig3": fig3,
        }
