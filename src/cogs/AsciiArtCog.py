import discord
from discord.ext import commands
from discord import app_commands
import requests
from bs4 import BeautifulSoup
import io

api_url = "https://www.instablank.com/ajax/ajax_asciiart_hangul_change.php"
class AsciiArtCog(commands.Cog):
    def __init__(self, client):
        self.client: commands.Bot = client
        self.imageCnt: int = 0

    def generate_ascii_art(self, text: str, mode: str = "default") -> str:
        """
        텍스트를 아스키 아트로 변환합니다.
        
        Args:
            text: 변환할 텍스트
            mode: 아스키 아트 스타일 (기본값: "default")
        
        Returns:
            str: 생성된 아스키 아트
        """
        
        data = {
            "or_text": text,
            "mode": mode
        }
        response = requests.post(url=api_url, data=data)
        
        ascii_art = ''
        if response.ok:
            # HTML 파싱
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # pre 태그에서 아스키 아트 추출
            pre_tag = soup.find('pre')
            
            if pre_tag:
                ascii_art = pre_tag.get_text().replace('`', 'ˋ')

        return ascii_art

    
    @app_commands.command(name="ascii", description="주어진 텍스트를 아스키 아트로 변환합니다.")
    @app_commands.describe(
        text="변환할 텍스트",
        mode="아스키 아트 크기 (기본: small)"
    )
    @app_commands.choices(mode=[
        app_commands.Choice(name="기본", value="default"),
        app_commands.Choice(name="작게", value="small"),
        app_commands.Choice(name="중간", value="middle"),
        app_commands.Choice(name="크게", value="big")
    ])
    async def ascii_art(self, interaction: discord.Interaction, text: str, mode: app_commands.Choice[str] = None):
        await interaction.response.defer()
        
        # mode가 None이면 기본값 "small" 사용
        selected_mode = mode.value if mode else "small"
        
        ascii_text = self.generate_ascii_art(text, selected_mode)
        
        # 길이 확인
        if len(ascii_text) > 2000:
            # 너무 길면 파일로 전송
            file = discord.File(
                io.BytesIO(ascii_text.encode('utf-8')),
                filename='ascii_art.txt'
            )
            await interaction.followup.send(content="ASCII 아트가 너무 커서 파일로 전송합니다.", file=file)
        else:
            await interaction.followup.send(content=f"```\n{ascii_text}\n```")
