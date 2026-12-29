from langchain.tools import tool
import os
from langchain_tavily import TavilySearch

@tool(parse_docstring=True)
def search_recipe_from_10000recipe(menu_name: str) -> str:
    """만개의레시피 사이트에서 특정 메뉴의 레시피 정보, 재료, 조리 순서를 검색합니다.

    Args:
        menu_name: 만들고자 하는 메뉴 이름 (예: 김치찌개, 파스타)

    Returns:
        만개의레시피 검색 결과 (재료 및 상세 조리 순서 포함)
    """
    try:
        search = TavilySearch(max_results=5, include_domains=["10000recipe.com"])
        result = search.invoke({"query": f"{menu_name} 레시피 만드는 법"})
        return (
            f"[만개의레시피 검색 결과: {menu_name}]\n"
            f"{result}\n"
            f"※ 위 검색된 내용을 바탕으로 사용자가 집에서 쉽게 따라 할 수 있도록 '필요한 재료'와 '단계별 조리 순서' 텍스트를 상세히 정리해서 제공해 주세요."
        )
    except Exception as e:
        return f"레시피 검색 실패: {str(e)}"

@tool(parse_docstring=True)
def search_nearby_restaurants(address: str, menu_name: str) -> str:
    """사용자의 주소 근처에서 특정 메뉴를 파는 맛집을 4~5곳 이상 검색하고 평점과 평가를 요약합니다.

    Args:
        address: 사용자의 현재 주소 또는 동 이름 (예: 수원시 영통구 망포동, 강남구)
        menu_name: 먹고 싶은 메뉴 이름 (예: 스파게티, 치킨, 초밥)

    Returns:
        근처 맛집 목록 (4~5곳 이상), 간략한 소개, 평점 및 평가 요약
    """
    try:
        search = TavilySearch(max_results=6, topic="general")
        result = search.invoke({"query": f"{address} {menu_name} 맛집 추천 리스트 평점 후기 인기순"})
        return (
            f"[근처 맛집 검색 결과 (다수 추천)]\n"
            f"- 위치: {address} / 메뉴: {menu_name}\n"
            f"{result}\n"
            f"※ 위 검색 결과에서 최소 4~5곳 이상의 다양한 맛집을 추출하여 각각의 특징, 평점, 평가를 보기 쉽게 정리해 주세요."
        )
    except Exception as e:
        return f"맛집 검색 실패: {str(e)}"

RECIPE_TOOLS = [
    search_recipe_from_10000recipe,
    search_nearby_restaurants,
]