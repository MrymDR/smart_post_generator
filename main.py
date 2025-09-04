# main.py
from generator import generate_caption
from storage import save_caption
from rich.console import Console

console = Console()

def main():
    console.print("[bold cyan]=== Smart Content Generator ===[/bold cyan]")
    
    topic = input("Enter the topic: ")
    tone = input("Enter the tone (funny, professional, motivational...): ")
    
    caption = generate_caption(topic, tone)
    
    console.print("\n[green]Generated Caption:[/green]")
    console.print(f"\"{caption}\"\n")
    
    save = input("Do you want to save it? (y/n): ").lower()
    if save == "y":
        save_caption(topic, tone, caption)
        console.print("[bold green]Saved successfully![/bold green]")
    else:
        console.print("[yellow]Not saved.[/yellow]")

if __name__ == "__main__":
    main()
