def denaturation(dna):
    # Split DNA into two strands
    return dna[:len(dna)//2], dna[len(dna)//2:]


def annealing(template, primer):
    # Check if primer matches part of template
    return primer in template


def extension(template, primer):
    # Simulate extension (very simplified)
    if primer in template:
        start = template.find(primer)
        return template[start:]
    return ""


def run_pcr(dna, primer, cycles):
    amplified = dna
    
    results = []
    
    for i in range(cycles):
        strand1, strand2 = denaturation(amplified)
        
        bind1 = annealing(strand1, primer)
        bind2 = annealing(strand2, primer)
        
        new1 = extension(strand1, primer) if bind1 else ""
        new2 = extension(strand2, primer) if bind2 else ""
        
        amplified += new1 + new2
        
        results.append({
            "cycle": i+1,
            "dna_length": len(amplified)
        })
    
    return amplified, results