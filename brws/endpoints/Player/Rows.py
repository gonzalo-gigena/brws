from brws.library.Row import Row


class last5(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Date', "td[@data-stat='date']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        (' ', "td[@data-stat='game_location']"),
        ('Opp', "td[@data-stat='opp_name_abbr']"),
        ('Result', "td[@data-stat='game_result']"),
        ('GS', "td[@data-stat='is_starter']"),
        ('Minutes Played', "td[@data-stat='mp']"),
        ('Field Goals', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('Field Goal Percentage', "td[@data-stat='fg_pct']"),
        ('3-Point Field Goals', "td[@data-stat='fg3']"),
        ('3-Point Field Goal Attempts', "td[@data-stat='fg3a']"),
        ('3-Point Field Goal Percentage', "td[@data-stat='fg3_pct']"),
        ('Free Throws', "td[@data-stat='ft']"),
        ('Free Throw Attempts', "td[@data-stat='fta']"),
        ('Free Throw Percentage', "td[@data-stat='ft_pct']"),
        ('Offensive Rebounds', "td[@data-stat='orb']"),
        ('Defensive Rebounds', "td[@data-stat='drb']"),
        ('Total Rebounds', "td[@data-stat='trb']"),
        ('Assists', "td[@data-stat='ast']"),
        ('Steals', "td[@data-stat='stl']"),
        ('Blocks', "td[@data-stat='blk']"),
        ('Turnovers', "td[@data-stat='tov']"),
        ('Personal Fouls', "td[@data-stat='pf']"),
        ('Points', "td[@data-stat='pts']"),
        ('GmSc', "td[@data-stat='game_score']"),
        ('Plus/Minus', "td[@data-stat='plus_minus']"),
    ]


class per_game_stats(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp_per_g']"),
        ('FG', "td[@data-stat='fg_per_g']"),
        ('FGA', "td[@data-stat='fga_per_g']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_g']"),
        ('3PA', "td[@data-stat='fg3a_per_g']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_g']"),
        ('2PA', "td[@data-stat='fg2a_per_g']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_g']"),
        ('FTA', "td[@data-stat='fta_per_g']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_g']"),
        ('DRB', "td[@data-stat='drb_per_g']"),
        ('TRB', "td[@data-stat='trb_per_g']"),
        ('AST', "td[@data-stat='ast_per_g']"),
        ('STL', "td[@data-stat='stl_per_g']"),
        ('BLK', "td[@data-stat='blk_per_g']"),
        ('TOV', "td[@data-stat='tov_per_g']"),
        ('PF', "td[@data-stat='pf_per_g']"),
        ('PTS', "td[@data-stat='pts_per_g']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class per_game_stats_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp_per_g']"),
        ('FG', "td[@data-stat='fg_per_g']"),
        ('FGA', "td[@data-stat='fga_per_g']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_g']"),
        ('3PA', "td[@data-stat='fg3a_per_g']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_g']"),
        ('2PA', "td[@data-stat='fg2a_per_g']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_g']"),
        ('FTA', "td[@data-stat='fta_per_g']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_g']"),
        ('DRB', "td[@data-stat='drb_per_g']"),
        ('TRB', "td[@data-stat='trb_per_g']"),
        ('AST', "td[@data-stat='ast_per_g']"),
        ('STL', "td[@data-stat='stl_per_g']"),
        ('BLK', "td[@data-stat='blk_per_g']"),
        ('TOV', "td[@data-stat='tov_per_g']"),
        ('PF', "td[@data-stat='pf_per_g']"),
        ('PTS', "td[@data-stat='pts_per_g']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class stathead_insights(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Highlight', "td[@data-stat='insight']"),
        (' ', "td[@data-stat='stat_value']"),
        ('In Stathead', "td[@data-stat='stathead']"),
    ]


class totals_stats(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3']"),
        ('3PA', "td[@data-stat='fg3a']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2']"),
        ('2PA', "td[@data-stat='fg2a']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft']"),
        ('FTA', "td[@data-stat='fta']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb']"),
        ('DRB', "td[@data-stat='drb']"),
        ('TRB', "td[@data-stat='trb']"),
        ('AST', "td[@data-stat='ast']"),
        ('STL', "td[@data-stat='stl']"),
        ('BLK', "td[@data-stat='blk']"),
        ('TOV', "td[@data-stat='tov']"),
        ('PF', "td[@data-stat='pf']"),
        ('PTS', "td[@data-stat='pts']"),
        ('Trp-Dbl', "td[@data-stat='tpl_dbl']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class totals_stats_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3']"),
        ('3PA', "td[@data-stat='fg3a']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2']"),
        ('2PA', "td[@data-stat='fg2a']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft']"),
        ('FTA', "td[@data-stat='fta']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb']"),
        ('DRB', "td[@data-stat='drb']"),
        ('TRB', "td[@data-stat='trb']"),
        ('AST', "td[@data-stat='ast']"),
        ('STL', "td[@data-stat='stl']"),
        ('BLK', "td[@data-stat='blk']"),
        ('TOV', "td[@data-stat='tov']"),
        ('PF', "td[@data-stat='pf']"),
        ('PTS', "td[@data-stat='pts']"),
        ('Trp-Dbl', "td[@data-stat='tpl_dbl']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class per_minute_stats(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg_per_minute_36']"),
        ('FGA', "td[@data-stat='fga_per_minute_36']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_minute_36']"),
        ('3PA', "td[@data-stat='fg3a_per_minute_36']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_minute_36']"),
        ('2PA', "td[@data-stat='fg2a_per_minute_36']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_minute_36']"),
        ('FTA', "td[@data-stat='fta_per_minute_36']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_minute_36']"),
        ('DRB', "td[@data-stat='drb_per_minute_36']"),
        ('TRB', "td[@data-stat='trb_per_minute_36']"),
        ('AST', "td[@data-stat='ast_per_minute_36']"),
        ('STL', "td[@data-stat='stl_per_minute_36']"),
        ('BLK', "td[@data-stat='blk_per_minute_36']"),
        ('TOV', "td[@data-stat='tov_per_minute_36']"),
        ('PF', "td[@data-stat='pf_per_minute_36']"),
        ('PTS', "td[@data-stat='pts_per_minute_36']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class per_minute_stats_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg_per_minute_36']"),
        ('FGA', "td[@data-stat='fga_per_minute_36']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_minute_36']"),
        ('3PA', "td[@data-stat='fg3a_per_minute_36']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_minute_36']"),
        ('2PA', "td[@data-stat='fg2a_per_minute_36']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_minute_36']"),
        ('FTA', "td[@data-stat='fta_per_minute_36']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_minute_36']"),
        ('DRB', "td[@data-stat='drb_per_minute_36']"),
        ('TRB', "td[@data-stat='trb_per_minute_36']"),
        ('AST', "td[@data-stat='ast_per_minute_36']"),
        ('STL', "td[@data-stat='stl_per_minute_36']"),
        ('BLK', "td[@data-stat='blk_per_minute_36']"),
        ('TOV', "td[@data-stat='tov_per_minute_36']"),
        ('PF', "td[@data-stat='pf_per_minute_36']"),
        ('PTS', "td[@data-stat='pts_per_minute_36']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class per_poss(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg_per_poss']"),
        ('FGA', "td[@data-stat='fga_per_poss']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_poss']"),
        ('3PA', "td[@data-stat='fg3a_per_poss']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_poss']"),
        ('2PA', "td[@data-stat='fg2a_per_poss']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_poss']"),
        ('FTA', "td[@data-stat='fta_per_poss']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_poss']"),
        ('DRB', "td[@data-stat='drb_per_poss']"),
        ('TRB', "td[@data-stat='trb_per_poss']"),
        ('AST', "td[@data-stat='ast_per_poss']"),
        ('STL', "td[@data-stat='stl_per_poss']"),
        ('BLK', "td[@data-stat='blk_per_poss']"),
        ('TOV', "td[@data-stat='tov_per_poss']"),
        ('PF', "td[@data-stat='pf_per_poss']"),
        ('PTS', "td[@data-stat='pts_per_poss']"),
        ('ORtg', "td[@data-stat='off_rtg']"),
        ('DRtg', "td[@data-stat='def_rtg']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class per_poss_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG', "td[@data-stat='fg_per_poss']"),
        ('FGA', "td[@data-stat='fga_per_poss']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3_per_poss']"),
        ('3PA', "td[@data-stat='fg3a_per_poss']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2_per_poss']"),
        ('2PA', "td[@data-stat='fg2a_per_poss']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft_per_poss']"),
        ('FTA', "td[@data-stat='fta_per_poss']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb_per_poss']"),
        ('DRB', "td[@data-stat='drb_per_poss']"),
        ('TRB', "td[@data-stat='trb_per_poss']"),
        ('AST', "td[@data-stat='ast_per_poss']"),
        ('STL', "td[@data-stat='stl_per_poss']"),
        ('BLK', "td[@data-stat='blk_per_poss']"),
        ('TOV', "td[@data-stat='tov_per_poss']"),
        ('PF', "td[@data-stat='pf_per_poss']"),
        ('PTS', "td[@data-stat='pts_per_poss']"),
        ('ORtg', "td[@data-stat='off_rtg']"),
        ('DRtg', "td[@data-stat='def_rtg']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class advanced(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('PER', "td[@data-stat='per']"),
        ('TS%', "td[@data-stat='ts_pct']"),
        ('3PAr', "td[@data-stat='fg3a_per_fga_pct']"),
        ('FTr', "td[@data-stat='fta_per_fga_pct']"),
        ('ORB%', "td[@data-stat='orb_pct']"),
        ('DRB%', "td[@data-stat='drb_pct']"),
        ('TRB%', "td[@data-stat='trb_pct']"),
        ('AST%', "td[@data-stat='ast_pct']"),
        ('STL%', "td[@data-stat='stl_pct']"),
        ('BLK%', "td[@data-stat='blk_pct']"),
        ('TOV%', "td[@data-stat='tov_pct']"),
        ('USG%', "td[@data-stat='usg_pct']"),
        ('OWS', "td[@data-stat='ows']"),
        ('DWS', "td[@data-stat='dws']"),
        ('WS', "td[@data-stat='ws']"),
        ('WS/48', "td[@data-stat='ws_per_48']"),
        ('OBPM', "td[@data-stat='obpm']"),
        ('DBPM', "td[@data-stat='dbpm']"),
        ('BPM', "td[@data-stat='bpm']"),
        ('VORP', "td[@data-stat='vorp']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class advanced_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('PER', "td[@data-stat='per']"),
        ('TS%', "td[@data-stat='ts_pct']"),
        ('3PAr', "td[@data-stat='fg3a_per_fga_pct']"),
        ('FTr', "td[@data-stat='fta_per_fga_pct']"),
        ('ORB%', "td[@data-stat='orb_pct']"),
        ('DRB%', "td[@data-stat='drb_pct']"),
        ('TRB%', "td[@data-stat='trb_pct']"),
        ('AST%', "td[@data-stat='ast_pct']"),
        ('STL%', "td[@data-stat='stl_pct']"),
        ('BLK%', "td[@data-stat='blk_pct']"),
        ('TOV%', "td[@data-stat='tov_pct']"),
        ('USG%', "td[@data-stat='usg_pct']"),
        ('OWS', "td[@data-stat='ows']"),
        ('DWS', "td[@data-stat='dws']"),
        ('WS', "td[@data-stat='ws']"),
        ('WS/48', "td[@data-stat='ws_per_48']"),
        ('OBPM', "td[@data-stat='obpm']"),
        ('DBPM', "td[@data-stat='dbpm']"),
        ('BPM', "td[@data-stat='bpm']"),
        ('VORP', "td[@data-stat='vorp']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class adj_shooting(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('TS%', "td[@data-stat='ts_pct']"),
        ('FTr', "td[@data-stat='fta_per_fga_pct']"),
        ('3PAr', "td[@data-stat='fg3a_per_fga_pct']"),
        ('FG+', "td[@data-stat='adj_fg_pct']"),
        ('2P+', "td[@data-stat='adj_fg2_pct']"),
        ('3P+', "td[@data-stat='adj_fg3_pct']"),
        ('eFG+', "td[@data-stat='adj_efg_pct']"),
        ('FT+', "td[@data-stat='adj_ft_pct']"),
        ('TS+', "td[@data-stat='adj_ts_pct']"),
        ('FTr+', "td[@data-stat='adj_fta_per_fga_pct']"),
        ('3PAr+', "td[@data-stat='adj_fg3a_per_fga_pct']"),
        ('FG Add', "td[@data-stat='fg_pts_added']"),
        ('TS Add', "td[@data-stat='ts_pts_added']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class adj_shooting_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('TS%', "td[@data-stat='ts_pct']"),
        ('FTr', "td[@data-stat='fta_per_fga_pct']"),
        ('3PAr', "td[@data-stat='fg3a_per_fga_pct']"),
        ('FG+', "td[@data-stat='adj_fg_pct']"),
        ('2P+', "td[@data-stat='adj_fg2_pct']"),
        ('3P+', "td[@data-stat='adj_fg3_pct']"),
        ('eFG+', "td[@data-stat='adj_efg_pct']"),
        ('FT+', "td[@data-stat='adj_ft_pct']"),
        ('TS+', "td[@data-stat='adj_ts_pct']"),
        ('FTr+', "td[@data-stat='adj_fta_per_fga_pct']"),
        ('3PAr+', "td[@data-stat='adj_fg3a_per_fga_pct']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class pbp_stats(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('PG%', "td[@data-stat='pct_1']"),
        ('SG%', "td[@data-stat='pct_2']"),
        ('SF%', "td[@data-stat='pct_3']"),
        ('PF%', "td[@data-stat='pct_4']"),
        ('C%', "td[@data-stat='pct_5']"),
        ('OnCourt', "td[@data-stat='plus_minus_on']"),
        ('On-Off', "td[@data-stat='plus_minus_net']"),
        ('BadPass', "td[@data-stat='tov_bad_pass']"),
        ('LostBall', "td[@data-stat='tov_lost_ball']"),
        ('Shoot', "td[@data-stat='fouls_shooting']"),
        ('Off.', "td[@data-stat='fouls_offensive']"),
        ('Shoot', "td[@data-stat='drawn_shooting']"),
        ('Off.', "td[@data-stat='drawn_offensive']"),
        ('PGA', "td[@data-stat='astd_pts']"),
        ('And1', "td[@data-stat='and1s']"),
        ('Blkd', "td[@data-stat='own_shots_blk']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class pbp_stats_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('PG%', "td[@data-stat='pct_1']"),
        ('SG%', "td[@data-stat='pct_2']"),
        ('SF%', "td[@data-stat='pct_3']"),
        ('PF%', "td[@data-stat='pct_4']"),
        ('C%', "td[@data-stat='pct_5']"),
        ('OnCourt', "td[@data-stat='plus_minus_on']"),
        ('On-Off', "td[@data-stat='plus_minus_net']"),
        ('BadPass', "td[@data-stat='tov_bad_pass']"),
        ('LostBall', "td[@data-stat='tov_lost_ball']"),
        ('Shoot', "td[@data-stat='fouls_shooting']"),
        ('Off.', "td[@data-stat='fouls_offensive']"),
        ('Shoot', "td[@data-stat='drawn_shooting']"),
        ('Off.', "td[@data-stat='drawn_offensive']"),
        ('PGA', "td[@data-stat='astd_pts']"),
        ('And1', "td[@data-stat='and1s']"),
        ('Blkd', "td[@data-stat='own_shots_blk']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class shooting(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('Dist.', "td[@data-stat='avg_dist']"),
        ('2P', "td[@data-stat='pct_fga_fg2a']"),
        ('0-3', "td[@data-stat='pct_fga_00_03']"),
        ('3-10', "td[@data-stat='pct_fga_03_10']"),
        ('10-16', "td[@data-stat='pct_fga_10_16']"),
        ('16-3P', "td[@data-stat='pct_fga_16_xx']"),
        ('3P', "td[@data-stat='pct_fga_fg3a']"),
        ('2P', "td[@data-stat='fg_pct_fg2a']"),
        ('0-3', "td[@data-stat='fg_pct_00_03']"),
        ('3-10', "td[@data-stat='fg_pct_03_10']"),
        ('10-16', "td[@data-stat='fg_pct_10_16']"),
        ('16-3P', "td[@data-stat='fg_pct_16_xx']"),
        ('3P', "td[@data-stat='fg_pct_fg3a']"),
        ('2P', "td[@data-stat='pct_ast_fg2']"),
        ('3P', "td[@data-stat='pct_ast_fg3']"),
        ('%FGA', "td[@data-stat='pct_fga_dunk']"),
        ('#', "td[@data-stat='fg_dunk']"),
        ('%3PA', "td[@data-stat='pct_fg3a_corner3']"),
        ('3P%', "td[@data-stat='fg_pct_corner3']"),
        ('Att.', "td[@data-stat='fg3a_heave']"),
        ('Md.', "td[@data-stat='fg3_heave']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class shooting_post(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Pos', "td[@data-stat='pos']"),
        ('G', "td[@data-stat='games']"),
        ('GS', "td[@data-stat='games_started']"),
        ('MP', "td[@data-stat='mp']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('Dist.', "td[@data-stat='avg_dist']"),
        ('2P', "td[@data-stat='pct_fga_fg2a']"),
        ('0-3', "td[@data-stat='pct_fga_00_03']"),
        ('3-10', "td[@data-stat='pct_fga_03_10']"),
        ('10-16', "td[@data-stat='pct_fga_10_16']"),
        ('16-3P', "td[@data-stat='pct_fga_16_xx']"),
        ('3P', "td[@data-stat='pct_fga_fg3a']"),
        ('2P', "td[@data-stat='fg_pct_fg2a']"),
        ('0-3', "td[@data-stat='fg_pct_00_03']"),
        ('3-10', "td[@data-stat='fg_pct_03_10']"),
        ('10-16', "td[@data-stat='fg_pct_10_16']"),
        ('16-3P', "td[@data-stat='fg_pct_16_xx']"),
        ('3P', "td[@data-stat='fg_pct_fg3a']"),
        ('2P', "td[@data-stat='pct_ast_fg2']"),
        ('3P', "td[@data-stat='pct_ast_fg3']"),
        ('%FGA', "td[@data-stat='pct_fga_dunk']"),
        ('#', "td[@data-stat='fg_dunk']"),
        ('%3PA', "td[@data-stat='pct_fg3a_corner3']"),
        ('3P%', "td[@data-stat='fg_pct_corner3']"),
        ('Att.', "td[@data-stat='fg3a_heave']"),
        ('Md.', "td[@data-stat='fg3_heave']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class highs_reg_season(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='season']"),
        ('Age', "td[@data-stat='age']"),
        ('Tm', "td[@data-stat='team']"),
        ('Lg', "td[@data-stat='league']"),
        ('MP', "td[@data-stat='time_on_court']"),
        ('Field Goals', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('3-Point Field Goals', "td[@data-stat='fg3']"),
        ('3-Point Field Goal Attempts', "td[@data-stat='fg3a']"),
        ('2-Point Field Goals', "td[@data-stat='fg2']"),
        ('2-point Field Goal Attempts', "td[@data-stat='fg2a']"),
        ('Free Throws', "td[@data-stat='ft']"),
        ('Free Throw Attempts', "td[@data-stat='fta']"),
        ('Offensive Rebounds', "td[@data-stat='orb']"),
        ('Defensive Rebounds', "td[@data-stat='drb']"),
        ('Total Rebounds', "td[@data-stat='trb']"),
        ('Assists', "td[@data-stat='ast']"),
        ('Steals', "td[@data-stat='stl']"),
        ('Blocks', "td[@data-stat='blk']"),
        ('Turnovers', "td[@data-stat='tov']"),
        ('Personal Fouls', "td[@data-stat='pf']"),
        ('Points', "td[@data-stat='pts']"),
        ('GmSc', "td[@data-stat='game_score']"),
    ]


class highs_playoffs(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='season']"),
        ('Age', "td[@data-stat='age']"),
        ('Tm', "td[@data-stat='team']"),
        ('Lg', "td[@data-stat='league']"),
        ('MP', "td[@data-stat='time_on_court']"),
        ('Field Goals', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('3-Point Field Goals', "td[@data-stat='fg3']"),
        ('3-Point Field Goal Attempts', "td[@data-stat='fg3a']"),
        ('2-Point Field Goals', "td[@data-stat='fg2']"),
        ('2-point Field Goal Attempts', "td[@data-stat='fg2a']"),
        ('Free Throws', "td[@data-stat='ft']"),
        ('Free Throw Attempts', "td[@data-stat='fta']"),
        ('Offensive Rebounds', "td[@data-stat='orb']"),
        ('Defensive Rebounds', "td[@data-stat='drb']"),
        ('Total Rebounds', "td[@data-stat='trb']"),
        ('Assists', "td[@data-stat='ast']"),
        ('Steals', "td[@data-stat='stl']"),
        ('Blocks', "td[@data-stat='blk']"),
        ('Turnovers', "td[@data-stat='tov']"),
        ('Personal Fouls', "td[@data-stat='pf']"),
        ('Points', "td[@data-stat='pts']"),
        ('GmSc', "td[@data-stat='game_score']"),
    ]


class playoffs_series(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='year_id']"),
        ('Age', "td[@data-stat='age']"),
        ('Team', "td[@data-stat='team_name_abbr']"),
        ('Lg', "td[@data-stat='comp_name_abbr']"),
        ('Round', "td[@data-stat='ps_round']"),
        ('Opp', "td[@data-stat='opp_name_abbr']"),
        ('W/L', "td[@data-stat='series_result']"),
        ('G', "td[@data-stat='games']"),
        ('MP', "td[@data-stat='mp_per_g']"),
        ('PTS', "td[@data-stat='pts_per_g']"),
        ('TRB', "td[@data-stat='trb_per_g']"),
        ('AST', "td[@data-stat='ast_per_g']"),
        ('STL', "td[@data-stat='stl_per_g']"),
        ('BLK', "td[@data-stat='blk_per_g']"),
        ('FG', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('FG%', "td[@data-stat='fg_pct']"),
        ('3P', "td[@data-stat='fg3']"),
        ('3PA', "td[@data-stat='fg3a']"),
        ('3P%', "td[@data-stat='fg3_pct']"),
        ('2P', "td[@data-stat='fg2']"),
        ('2PA', "td[@data-stat='fg2a']"),
        ('2P%', "td[@data-stat='fg2_pct']"),
        ('eFG%', "td[@data-stat='efg_pct']"),
        ('FT', "td[@data-stat='ft']"),
        ('FTA', "td[@data-stat='fta']"),
        ('FT%', "td[@data-stat='ft_pct']"),
        ('ORB', "td[@data-stat='orb']"),
        ('DRB', "td[@data-stat='drb']"),
        ('TRB', "td[@data-stat='trb']"),
        ('AST', "td[@data-stat='ast']"),
        ('STL', "td[@data-stat='stl']"),
        ('BLK', "td[@data-stat='blk']"),
        ('TOV', "td[@data-stat='tov']"),
        ('PF', "td[@data-stat='pf']"),
        ('PTS', "td[@data-stat='pts']"),
        ('Awards', "td[@data-stat='awards']"),
    ]


class all_star(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='season']"),
        ('Age', "td[@data-stat='age']"),
        ('Tm', "td[@data-stat='team_id']"),
        ('Lg', "td[@data-stat='lg_id']"),
        ('Pos', "td[@data-stat='pos']"),
        ('Games', "td[@data-stat='g']"),
        ('Games Started', "td[@data-stat='gs']"),
        ('Minutes Played', "td[@data-stat='mp']"),
        ('Field Goals', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('Field Goal Percentage', "td[@data-stat='fg_pct']"),
        ('3-Point Field Goals', "td[@data-stat='fg3']"),
        ('3-Point Field Goal Attempts', "td[@data-stat='fg3a']"),
        ('3-Point Field Goal Percentage', "td[@data-stat='fg3_pct']"),
        ('Free Throws', "td[@data-stat='ft']"),
        ('Free Throw Attempts', "td[@data-stat='fta']"),
        ('Free Throw Percentage', "td[@data-stat='ft_pct']"),
        ('Offensive Rebounds', "td[@data-stat='orb']"),
        ('Total Rebounds', "td[@data-stat='trb']"),
        ('Assists', "td[@data-stat='ast']"),
        ('Steals', "td[@data-stat='stl']"),
        ('Blocks', "td[@data-stat='blk']"),
        ('Turnovers', "td[@data-stat='tov']"),
        ('Personal Fouls', "td[@data-stat='pf']"),
        ('Points', "td[@data-stat='pts']"),
    ]


class sims_thru(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Player', "td[@data-stat='player']"),
        ('Sim', "td[@data-stat='sim_score']"),
        ('1', "td[@data-stat='year1']"),
        ('2', "td[@data-stat='year2']"),
        ('3', "td[@data-stat='year3']"),
        ('4', "td[@data-stat='year4']"),
        ('5', "td[@data-stat='year5']"),
        ('6', "td[@data-stat='year6']"),
        ('7', "td[@data-stat='year7']"),
        ('8', "td[@data-stat='year8']"),
        ('9', "td[@data-stat='year9']"),
        ('10', "td[@data-stat='year10']"),
        ('11', "td[@data-stat='year11']"),
        ('12', "td[@data-stat='year12']"),
        ('13', "td[@data-stat='year13']"),
        ('14', "td[@data-stat='year14']"),
    ]


class sims_career(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Player', "td[@data-stat='player']"),
        ('Sim', "td[@data-stat='sim_score']"),
        ('1', "td[@data-stat='year1']"),
        ('2', "td[@data-stat='year2']"),
        ('3', "td[@data-stat='year3']"),
        ('4', "td[@data-stat='year4']"),
        ('5', "td[@data-stat='year5']"),
        ('6', "td[@data-stat='year6']"),
        ('7', "td[@data-stat='year7']"),
        ('8', "td[@data-stat='year8']"),
        ('9', "td[@data-stat='year9']"),
        ('10', "td[@data-stat='year10']"),
        ('11', "td[@data-stat='year11']"),
        ('12', "td[@data-stat='year12']"),
        ('13', "td[@data-stat='year13']"),
        ('14', "td[@data-stat='year14']"),
        ('15', "td[@data-stat='year15']"),
        ('16', "td[@data-stat='year16']"),
        ('17', "td[@data-stat='year17']"),
        ('18', "td[@data-stat='year18']"),
        ('19', "td[@data-stat='year19']"),
    ]


class all_college_stats(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='season']"),
        ('Age', "td[@data-stat='age']"),
        ('College', "td[@data-stat='college_id']"),
        ('Games', "td[@data-stat='g']"),
        ('Minutes Played', "td[@data-stat='mp']"),
        ('Field Goals', "td[@data-stat='fg']"),
        ('FGA', "td[@data-stat='fga']"),
        ('3-Point Field Goals', "td[@data-stat='fg3']"),
        ('3-Point Field Goal Attempts', "td[@data-stat='fg3a']"),
        ('Free Throws', "td[@data-stat='ft']"),
        ('Free Throw Attempts', "td[@data-stat='fta']"),
        ('Offensive Rebounds', "td[@data-stat='orb']"),
        ('Total Rebounds', "td[@data-stat='trb']"),
        ('Assists', "td[@data-stat='ast']"),
        ('Steals', "td[@data-stat='stl']"),
        ('Blocks', "td[@data-stat='blk']"),
        ('Turnovers', "td[@data-stat='tov']"),
        ('Personal Fouls', "td[@data-stat='pf']"),
        ('Points', "td[@data-stat='pts']"),
        ('Field Goal Percentage', "td[@data-stat='fg_pct']"),
        ('3-Point Field Goal Percentage', "td[@data-stat='fg3_pct']"),
        ('Free Throw Percentage', "td[@data-stat='ft_pct']"),
        ('Minutes Played Per Game', "td[@data-stat='mp_per_g']"),
        ('Points Per Game', "td[@data-stat='pts_per_g']"),
        ('Total Rebounds Per Game', "td[@data-stat='trb_per_g']"),
        ('Assists Per Game', "td[@data-stat='ast_per_g']"),
    ]


class all_salaries(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
        ('Season', "td[@data-stat='season']"),
        ('Team', "td[@data-stat='team_name']"),
        ('Lg', "td[@data-stat='lg_id']"),
        ('Salary', "td[@data-stat='salary']"),
    ]


class contracts_gsw(Row):
  def __init__(self, html):
    self.html = html

  @property
  def columns(self):
    return [
    ]
