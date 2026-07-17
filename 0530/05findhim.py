"""Find him"""
def hint(sen):
    """finding"""
    him = "him"
    if him in sen:
        print(f"Found him at {sen.find("him")}")
    else:
        print("Him not found!")
hint(input())