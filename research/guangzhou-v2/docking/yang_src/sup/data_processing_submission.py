import os
from pathlib import Path

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(
    os.environ.get("PRIVATE_TUTORING_PROJECT_ROOT", Path(__file__).resolve().parent)
).expanduser().resolve()
DATA_ROOT = Path(os.environ.get("CFPS_DATA_ROOT", PROJECT_ROOT / "data")).expanduser().resolve()
OUTPUT_DIR = Path(os.environ.get("CFPS_OUTPUT_DIR", PROJECT_ROOT / "output")).expanduser().resolve()
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def make_year_panel(adult: pd.DataFrame,
                    child: pd.DataFrame,
                    famconf: pd.DataFrame,
                    famecon: pd.DataFrame,
                    household_suffix: str = "_hh") -> pd.DataFrame:


    for name, df, need in [
        ("adult", adult, ["pid"]),
        ("child", child, ["pid"]),
        ("famconf", famconf, ["pid", "fid"]),
        ("famecon", famecon, ["fid"]),
    ]:
        missing = [c for c in need if c not in df.columns]
        if missing:
            raise KeyError(f"{name} is missing required columns: {missing}")


    person = pd.concat([adult, child], ignore_index=True)
    person = person.drop_duplicates(subset="pid", keep="first")


    def _coerce_keys(df):
        if "pid" in df.columns:
            df["pid"] = pd.to_numeric(df["pid"], errors="coerce").astype("Int64")
        if "fid" in df.columns:
            df["fid"] = pd.to_numeric(df["fid"], errors="coerce").astype("Int64")
        for pcol in ("pid_m", "pid_f"):
            if pcol in df.columns:
                df[pcol] = pd.to_numeric(df[pcol], errors="coerce").astype("Int64")
        return df

    person  = _coerce_keys(person)
    famconf = _coerce_keys(famconf)
    famecon = _coerce_keys(famecon)


    person = person.drop(columns=["fid"], errors="ignore")
    pid_fid = famconf.loc[:, ["pid", "fid"]].drop_duplicates(subset="pid", keep="first")
    df = person.merge(pid_fid, on="pid", how="left", validate="one_to_one")


    df_year = df.merge(famecon, on="fid", how="left", suffixes=("", household_suffix))


    first_cols = [c for c in ["pid", "fid"] if c in df_year.columns]
    other_cols = [c for c in df_year.columns if c not in first_cols]
    df_year = df_year[first_cols + other_cols]

    return df_year


def add_tutoring_participation_vars(df_year: pd.DataFrame, year: int) -> pd.DataFrame:


    class_var_map = {
        2012: "wg2",
        2014: "wg2",
        2016: "pt1",
        2018: "wt1",
        2020: "wt1",
        2022: "wt1",
    }
    school_var_map = {
        2016: "pt2",
        2018: "wt2",
        2020: "wt2",
        2022: "wt2",
    }

    def _to01(s):
        if s is None:
            return pd.Series([pd.NA]*len(df_year), index=df_year.index, dtype="Int64")
        s = pd.to_numeric(s, errors="coerce")

        s = s.where(~s.isin([8, 9, 96, 97, 98, 99, -8, -1]))

        s = s.replace({2: 0})
        s = s.where(s.isin([0, 1]))
        return s.astype("Int64")

    class_src  = class_var_map.get(int(year))
    school_src = school_var_map.get(int(year))

    if class_src in df_year.columns:
        df_year["tutor_class_part"] = _to01(df_year[class_src])
    else:
        df_year["tutor_class_part"] = pd.NA

    if school_src in df_year.columns:
        df_year["tutor_school_part"] = _to01(df_year[school_src])
    else:
        df_year["tutor_school_part"] = pd.NA

    return df_year


famconf_2010 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2010/ecfps2010famconf_nat072016.dta',
    convert_categoricals=False)
famecon_2010 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2010/ecfps2010famecon_201906.dta',
    convert_categoricals=False)
adult_2010 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2010/ecfps2010adult_201906.dta',
    convert_categoricals=False)
child_2010 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2010/ecfps2010child_201906.dta',
    convert_categoricals=False)

df2010 = make_year_panel(adult_2010, child_2010, famconf_2010, famecon_2010)
df2010 = add_tutoring_participation_vars(df2010, 2010)


famconf_2012 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2012/ecfps2012famconf_092015.dta',
    convert_categoricals=False)
famecon_2012 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2012/ecfps2012famecon_201906.dta',
    convert_categoricals=False)
adult_2012 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2012/ecfps2012adult_202505.dta',
    convert_categoricals=False)
child_2012 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2012/ecfps2012child_201906.dta',
    convert_categoricals=False)

adult_2012   = adult_2012.rename(columns={"fid12": "fid"})
child_2012   = child_2012.rename(columns={"fid12": "fid"})
famconf_2012 = famconf_2012.rename(columns={"fid12": "fid"})
famecon_2012 = famecon_2012.rename(columns={"fid12": "fid"})

df2012 = make_year_panel(adult_2012, child_2012, famconf_2012, famecon_2012)
df2012 = add_tutoring_participation_vars(df2012, 2012)


famconf_2014 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2014/ecfps2014famconf_170630.dta',
    convert_categoricals=False)
famecon_2014 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2014/ecfps2014famecon_201906.dta',
    convert_categoricals=False)
adult_2014 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2014/ecfps2014adult_201906.dta',
    convert_categoricals=False)
child_2014 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2014/ecfps2014child_201906.dta',
    convert_categoricals=False)

adult_2014   = adult_2014.rename(columns={"fid14": "fid"})
child_2014   = child_2014.rename(columns={"fid14": "fid"})
famconf_2014 = famconf_2014.rename(columns={"fid14": "fid"})
famecon_2014 = famecon_2014.rename(columns={"fid14": "fid"})

df2014 = make_year_panel(adult_2014, child_2014, famconf_2014, famecon_2014)
df2014 = add_tutoring_participation_vars(df2014, 2014)


famconf_2016 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2016/ecfps2016famconf_201804.dta',
    convert_categoricals=False)
famecon_2016 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2016/ecfps2016famecon_201807.dta',
    convert_categoricals=False)
adult_2016 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2016/ecfps2016adult_201906.dta',
    convert_categoricals=False)
child_2016 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2016/ecfps2016child_201906.dta',
    convert_categoricals=False)

adult_2016   = adult_2016.rename(columns={"fid16": "fid"})
child_2016   = child_2016.rename(columns={"fid16": "fid"})
famconf_2016 = famconf_2016.rename(columns={"fid16": "fid"})
famecon_2016 = famecon_2016.rename(columns={"fid16": "fid"})

df2016 = make_year_panel(adult_2016, child_2016, famconf_2016, famecon_2016)
df2016 = add_tutoring_participation_vars(df2016, 2016)


famconf_2018 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2018/ecfps2018famconf_202008.dta',
    convert_categoricals=False)
famecon_2018 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2018/ecfps2018famecon_202101.dta',
    convert_categoricals=False)
adult_2018 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2018/ecfps2018person_202012.dta',
    convert_categoricals=False)
child_2018 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2018/ecfps2018childproxy_202012.dta',
    convert_categoricals=False)

adult_2018   = adult_2018.rename(columns={"fid18": "fid"})
child_2018   = child_2018.rename(columns={"fid18": "fid"})
famconf_2018 = famconf_2018.rename(columns={"fid18": "fid"})
famecon_2018 = famecon_2018.rename(columns={"fid18": "fid"})

df2018 = make_year_panel(adult_2018, child_2018, famconf_2018, famecon_2018)
df2018 = add_tutoring_participation_vars(df2018, 2018)


famconf_2020 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2020/cfps2020famconf_202306.dta',
    convert_categoricals=False)
famecon_2020 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2020/cfps2020famecon_202306.dta',
    convert_categoricals=False)
adult_2020 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2020/cfps2020person_202306.dta',
    convert_categoricals=False)
child_2020 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2020/cfps2020childproxy_202306.dta',
    convert_categoricals=False)

adult_2020   = adult_2020.rename(columns={"fid20": "fid"})
child_2020   = child_2020.rename(columns={"fid20": "fid"})
famconf_2020 = famconf_2020.rename(columns={"fid20": "fid"})
famecon_2020 = famecon_2020.rename(columns={"fid20": "fid"})

df2020 = make_year_panel(adult_2020, child_2020, famconf_2020, famecon_2020)
df2020 = add_tutoring_participation_vars(df2020, 2020)


famconf_2022 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2022/cfps2022famconf_202410.dta',
    convert_categoricals=False)
famecon_2022 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2022/cfps2022famecon_202410.dta',
    convert_categoricals=False)
adult_2022 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2022/cfps2022person_202410.dta',
    convert_categoricals=False)
child_2022 = pd.read_stata(
    DATA_ROOT / 'CFPS2010-2022/CFPS2022/cfps2022childproxy_202410.dta',
    convert_categoricals=False)

adult_2022   = adult_2022.rename(columns={"fid20": "fid"})
child_2022   = child_2022.rename(columns={"fid20": "fid"})
famconf_2022 = famconf_2022.rename(columns={"fid20": "fid"})
famecon_2022 = famecon_2022.rename(columns={"fid20": "fid"})

df2022 = make_year_panel(adult_2022, child_2022, famconf_2022, famecon_2022)
df2022 = add_tutoring_participation_vars(df2022, 2022)


CANON = [
    "pid","fid","year",
    "w_hh_xs","w_ind_xs","w_hh_panel","w_ind_panel",
    "provcd","urban","gender","age","family_size","pid_f","pid_m",
    "hh_inc_net","hh_wage","hh_property","hh_transfer","hh_operate",
    "ind_income",
    "employ","work_days_m","work_hours_d","work_hours_w",
    "hh_cons","edu_total","edu_tutor","edu_school",
    "hh_asset",
    "edu_highest","edu_years","school_stage","in_school",
    "junior_type","senior_type","college_type","undergrad_type","bachelor_grad",
    "edu_public",
    "math_score","word_score",
    "mem_immed","mem_delay",
    "digit_span_fw","digit_span_bw",

    "tutor_class_part",
    "tutor_school_part",
]

MAPS = {
    2010: {
        "pid":"pid","fid":"fid",
        "fswt_nat":"w_hh_xs","rswt_nat":"w_ind_xs",
        "provcd":"provcd","urban":"urban","gender":"gender","qa1age":"age","familysize":"family_size",
        "pid_f":"pid_f","pid_m":"pid_m",
        "faminc_net":"hh_inc_net","finc":"hh_wage","fproperty":"hh_property",
        "welfare":"hh_transfer","foperate_net":"hh_operate",
        "income":"ind_income",
        "qg3":"employ","qg402":"work_days_m","qg403":"work_hours_d",
        "pce":"hh_cons","wd5total":"edu_total","wd503":"edu_tutor",
        "total_asset":"hh_asset",
        "cfps2010edu":"edu_highest","cfps2010eduy_im":"edu_years",
        "cfps2010sch":"school_stage","qd3":"in_school",
        "kr3":"junior_type","kr4":"senior_type","kr5":"college_type","kr6":"undergrad_type","qc307":"bachelor_grad",
        "mathtest":"math_score","wordtest":"word_score",

    },
    2012: {
        "pid":"pid","fid":"fid",
        "fswt_natcs12":"w_hh_xs","fswt_natpn1012":"w_hh_panel",
        "rswt_natcs12":"w_ind_xs","rswt_natpn1012":"w_ind_panel",
        "provcd":"provcd","urban12":"urban","cfps2012_gender_best":"gender","qv201b":"age","familysize":"family_size",
        "pid_f":"pid_f","pid_m":"pid_m",
        "fincome2_adj":"hh_inc_net","wage_2_adj":"hh_wage","fproperty_2":"hh_property",
        "ftransfer_2":"hh_transfer","foperate_2":"hh_operate",
        "income":"ind_income",
        "qg101":"employ","qg413":"work_days_m","qg414":"work_hours_d",
        "pce":"hh_cons","wd5total":"edu_total","wd503m":"edu_tutor",
        "total_asset":"hh_asset",
        "cfps2012edu":"edu_highest","cfps2012eduy_im":"edu_years",
        "cfps2012sch":"school_stage","wc01":"in_school",
        "kr3":"junior_type","kr4":"senior_type","kr5m":"college_type","kr6m":"undergrad_type","kw704":"bachelor_grad",
        "dwr":"mem_delay","iwr":"mem_immed",
        "ns_w":"digit_span_fw","ns_wse":"digit_span_bw",

        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
    2014: {
        "pid":"pid","fid":"fid",
        "fswt_natcs14":"w_hh_xs","fswt_natpn1014":"w_hh_panel",
        "rswt_natcs14":"w_ind_xs","rswt_natpn1014":"w_ind_panel",
        "provcd14":"provcd","urban14":"urban","cfps_gender":"gender","cfps2014_age":"age","familysize":"family_size",
        "pid_f":"pid_f","pid_m":"pid_m",
        "fincome2":"hh_inc_net","fwage_2":"hh_wage","fproperty_2":"hh_property",
        "ftransfer_2":"hh_transfer","foperate_2":"hh_operate","income":"ind_income",
        "employ2014":"employ","qg6":"work_hours_w","qg12":"work_income_y",
        "pce":"hh_cons","wd5total":"edu_total","wd503m":"edu_tutor",
        "total_asset":"hh_asset",
        "cfps2014edu":"edu_highest","cfps2014eduy_im":"edu_years",
        "cfps2014sch":"school_stage","wc01":"in_school",
        "kr3":"junior_type","kr4":"senior_type","kr5m":"college_type","kr6m":"undergrad_type",
        "kw704":"bachelor_grad",
        "mathtest14":"math_score","wordtest14":"word_score",
        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
    2016: {
        "pid":"pid","fid":"fid",
        "fswt_natcs16":"w_hh_xs","fswt_natpn1016":"w_hh_panel",
        "rswt_natcs16":"w_ind_xs","rswt_natpn1016":"w_ind_panel",
        "provcd16":"provcd","urban16":"urban","cfps_gender":"gender","cfps_age":"age","familysize16":"family_size",
        "pid_f":"pid_f","pid_m":"pid_m",
        "fincome2":"hh_inc_net","fwage_2":"hh_wage","fproperty_2":"hh_property",
        "ftransfer_2":"hh_transfer","foperate_2":"hh_operate","income":"ind_income",
        "employ":"employ","qg6":"work_hours_w","qg12":"work_income_y",
        "pce":"hh_cons","pd5total":"edu_total","pd503r":"edu_tutor","pd501b":"edu_school",
        "total_asset":"hh_asset",
        "cfps2016edu":"edu_highest","cfps2016eduy_im":"edu_years",
        "cfps2016sch":"school_stage","pc1":"in_school",
        "ps4":"junior_type","ps5":"senior_type","ps7":"college_type","ps8":"undergrad_type",
        "kw704_b_1":"bachelor_grad","ps601":"edu_public",
        "dwr":"mem_delay","iwr":"mem_immed",
        "ns_w":"digit_span_fw","ns_wse":"digit_span_bw",
        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
    2018: {
        "pid":"pid","fid":"fid",
        "fswt_natcs18n":"w_hh_xs",
        "rswt_natcs18n":"w_ind_xs","rswt_natpn1018n":"w_ind_panel",
        "provcd18":"provcd","urban18":"urban","gender":"gender","age":"age","familysize18":"family_size",
        "pid_a_f":"pid_f","pid_a_m":"pid_m",
        "fincome2":"hh_inc_net","fwage_2":"hh_wage","fproperty_2":"hh_property",
        "ftransfer_2":"hh_transfer","foperate_2":"hh_operate","income":"ind_income",
        "employ":"employ","qg6":"work_hours_w","qg12":"work_income_y",
        "pce":"hh_cons","wd5total":"edu_total","wd503r":"edu_tutor","wd501b":"edu_school",
        "total_asset":"hh_asset",
        "cfps2018edu":"edu_highest","cfps2018eduy_im":"edu_years",
        "cfps2018sch":"school_stage","qc1":"in_school","qs601":"edu_public",
        "qs4_b_1":"junior_type","qs5":"senior_type","qs7":"college_type","qs8":"undergrad_type","kw1004_b_5":"bachelor_grad",
        "mathtest18":"math_score","wordtest18":"word_score",
        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
    2020: {
        "pid":"pid","fid":"fid",
        "fswt_natcs20n":"w_hh_xs",
        "rswt_natcs20n":"w_ind_xs","rswt_natpn1020n":"w_ind_panel",
        "provcd20":"provcd","urban20":"urban","gender":"gender","age":"age","familysize20":"family_size",
        "pid_a_f":"pid_f","pid_a_m":"pid_m",
        "fincome1":"hh_inc_net","fwage_1":"hh_wage","fproperty_1":"hh_property",
        "ftransfer_1":"hh_transfer","foperate_1":"hh_operate","emp_income":"ind_income",
        "employ":"employ","qg6":"work_hours_w","qg12":"work_income_y",
        "pce":"hh_cons","wd5total":"edu_total","wd503r":"edu_tutor","wd501b":"edu_school",
        "total_asset":"hh_asset",
        "cfps2020edu":"edu_highest","cfps2020eduy_im":"edu_years",
        "cfps2020sch":"school_stage","qc1":"in_school","qs601":"edu_public",
        "qs4_b_1":"junior_type","qs5":"senior_type","qs7":"college_type","qs8":"undergrad_type","kw1004_b_5":"bachelor_grad",
        "dwr":"mem_delay","iwr":"mem_immed",
        "ns_w":"digit_span_fw","ns_wse":"digit_span_bw",
        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
    2022: {
        "pid":"pid","fid":"fid",
        "fswt_natcs22n":"w_hh_xs",
        "rswt_natcs22n":"w_ind_xs","rswt_natpn1022n":"w_ind_panel",
        "provcd22":"provcd","urban22":"urban","gender":"gender","age":"age","familysize22":"family_size",
        "pid_a_f":"pid_f","pid_a_m":"pid_m",
        "fincome1":"hh_inc_net","fwage_1":"hh_wage","fproperty_1":"hh_property",
        "ftransfer_1":"hh_transfer","foperate_1":"hh_operate","emp_income":"ind_income",
        "employ":"employ","qg6":"work_hours_w","qg12":"work_income_y",
        "pce":"hh_cons","wd5total":"edu_total","wd503r":"edu_tutor","wd501b":"edu_school",
        "total_asset":"hh_asset",
        "cfps2022edu":"edu_highest","cfps2022eduy_im":"edu_years",
        "cfps2022sch":"school_stage","qc1":"in_school","qs601":"edu_public",
        "qs4_b_1":"junior_type","qs5":"senior_type","qs7":"college_type","qs8":"undergrad_type","kw1004_b_5":"bachelor_grad",
        "mathtest22":"math_score","wordtest22":"word_score",
        "tutor_class_part":"tutor_class_part",
        "tutor_school_part":"tutor_school_part",
    },
}


def harmonize_year(df, year):
    df = df.replace({-8: np.nan, -1: np.nan}).copy()
    mapper = MAPS[year]
    keep_raw = [c for c in mapper.keys() if c in df.columns]
    out = df[keep_raw].rename(columns=mapper)

    for col in CANON:
        if col not in out.columns:
            out[col] = pd.NA

    for key in ("pid","fid","pid_f","pid_m"):
        if key in out.columns:
            out[key] = pd.to_numeric(out[key], errors="coerce").astype("Int64")

    out["year"] = year
    return out[CANON]


panels = {
    2010: df2010, 2012: df2012, 2014: df2014, 2016: df2016,
    2018: df2018, 2020: df2020, 2022: df2022
}

harmonized_list = [harmonize_year(panels[y], y) for y in sorted(panels)]
panel_long = pd.concat(harmonized_list, ignore_index=True)

for bcol in ["employ","in_school","bachelor_grad",
             "tutor_class_part","tutor_school_part"]:
    if bcol in panel_long.columns:
        panel_long[bcol] = pd.to_numeric(panel_long[bcol], errors="coerce")

print(panel_long.shape)
print(panel_long.head(3))


print(panel_long[["year","tutor_class_part","tutor_school_part"]]
      .value_counts(dropna=False).head(20))


def clean_panel(panel_long: pd.DataFrame,
                must_have=("pid","fid","year","provcd"),
                weight_options=(("w_hh_xs",),),
                enforce_int=("pid","fid","year","provcd"),
                verbose=True):


    df = panel_long.copy()


    for col in enforce_int:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")
    if "age" in df.columns:
        df["age"] = pd.to_numeric(df["age"], errors="coerce")


    miss_counts = {col: int(df[col].isna().sum()) for col in must_have if col in df.columns}


    if len(weight_options) == 0:
        weight_ok = pd.Series(True, index=df.index)
    else:
        group_ok_list = []
        for group in weight_options:

            cond = pd.Series(False, index=df.index)
            for w in group:
                if w in df.columns:
                    cond = cond | (df[w].notna() & (pd.to_numeric(df[w], errors="coerce") > 0))
            group_ok_list.append(cond)

        weight_ok = group_ok_list[0]
        for g in group_ok_list[1:]:
            weight_ok = weight_ok | g


    must_ok = pd.Series(True, index=df.index)
    for col in must_have:
        if col in df.columns:
            must_ok = must_ok & df[col].notna()
        else:

            must_ok = must_ok & False


    keep_mask = must_ok & weight_ok
    panel_clean = df.loc[keep_mask].copy()


    report = {
        "n_orig": len(df),
        "n_keep": len(panel_clean),
        "drop_rate": 1 - len(panel_clean)/len(df) if len(df)>0 else np.nan,
        "miss_counts_must": miss_counts,
        "n_weight_ok": int(weight_ok.sum()),
        "n_must_ok": int(must_ok.sum()),
    }

    if verbose:
        print("=== Cleaning report ===")
        print(f"Original observations: {report['n_orig']}")
        print(f"Retained observations: {report['n_keep']}")
        print(f"Dropped share: {report['drop_rate']:.2%}")
        print("\nMissing values in required columns:")
        for k,v in report["miss_counts_must"].items():
            print(f"  {k}: {v}")
        print(f"\nObservations with a valid weight: {report['n_weight_ok']}")
        print(f"Observations satisfying required-column conditions: {report['n_must_ok']}")
        print("\nWeight rule: at least one of the following groups must be satisfied:")
        for i,group in enumerate(weight_options,1):
            print(f"  Group {i}: {', '.join(group)} (at least one non-missing positive value)")

    return panel_clean, report


panel_clean, rep = clean_panel(
    panel_long,
    must_have=("pid","fid","year","provcd"),
    weight_options=(("w_hh_xs",),),
)


panel_clean["edu_highest"] = pd.to_numeric(panel_clean["edu_highest"], errors="coerce")


edu_map_new2old = {
    0: 1,
    3: 2,
    4: 3,
    5: 4,
    6: 5,
    7: 6,
    8: 7,
    9: 8,
    10: 1,
}


mask_newscheme = panel_clean["year"] >= 2018


panel_clean["edu_highest_raw"] = panel_clean["edu_highest"]


panel_clean.loc[mask_newscheme, "edu_highest"] = (
    panel_clean.loc[mask_newscheme, "edu_highest"]
    .map(edu_map_new2old)
    .fillna(panel_clean.loc[mask_newscheme, "edu_highest"])
)


panel_clean["edu_highest"] = panel_clean["edu_highest"].astype("Int64")


panel_clean.loc[panel_clean["edu_highest"] == 9, "edu_highest"] = 1


def build_cpi_level_from_wide(cpi_wide: pd.DataFrame,
                              prov_col="province",
                              base_year=2010,
                              year_is_cols=True,
                              value_name="cpi_py100",
                              out_col="cpi_level_2010eq100"):

    cpi = cpi_wide.copy()
    cpi[prov_col] = pd.to_numeric(cpi[prov_col], errors="coerce").astype("Int64")


    year_cols = [c for c in cpi.columns if str(c).isdigit()]
    cpi_long = cpi.melt(id_vars=[prov_col], value_vars=year_cols,
                        var_name="year", value_name=value_name)
    cpi_long["year"] = pd.to_numeric(cpi_long["year"], errors="coerce").astype("Int64")
    cpi_long[value_name] = pd.to_numeric(cpi_long[value_name], errors="coerce")


    def to_level(g):
        g = g.sort_values("year").copy()
        g["ratio"] = g[value_name] / 100.0
        g["level_raw"] = 1.0
        for i in range(1, len(g)):
            r = g.iloc[i]["ratio"]
            g.iloc[i, g.columns.get_loc("level_raw")] = g.iloc[i-1]["level_raw"] * (r if pd.notna(r) else 1.0)

        if (g["year"] == base_year).any():
            base_val = float(g.loc[g["year"] == base_year, "level_raw"].iloc[0])
        else:

            base_val = float(g["level_raw"].iloc[0])

        g[out_col] = g["level_raw"] / base_val * 100.0
        return g[[prov_col, "year", out_col]]

    cpi_level = cpi_long.groupby(prov_col, group_keys=False).apply(to_level)
    return cpi_level.reset_index(drop=True)


def compute_eq_size_from_famconf(famconf_by_year: dict, child_age_cut=16) -> pd.DataFrame:

    frames = []
    for year, fc in famconf_by_year.items():
        g = fc.copy()
        if "age" not in g.columns:
            if "birthy" in g.columns:
                g["age"] = year - pd.to_numeric(g["birthy"], errors="coerce")
            else:
                g["age"] = np.nan
        g["age"] = pd.to_numeric(g["age"], errors="coerce")


        is_child = g["age"].lt(child_age_cut) & g["age"].notna()
        is_adult = (~is_child) | g["age"].isna()

        g["_child"] = is_child.astype(int)
        g["_adult"] = is_adult.astype(int)

        hh = g.groupby("fid", as_index=False)[["_adult","_child"]].sum()
        hh["first_adult"] = (hh["_adult"] > 0).astype(int)
        hh["other_adult"] = (hh["_adult"] - hh["first_adult"]).clip(lower=0)


        hh["eq_size"] = hh["first_adult"]*1.0 + hh["other_adult"]*0.5 + hh["_child"]*0.3
        hh["year"] = year
        frames.append(hh[["year","fid","eq_size"]])

    eq_tbl = pd.concat(frames, ignore_index=True)
    return eq_tbl


def add_cpi_eq_and_make_amounts(panel_clean: pd.DataFrame,
                                cpi_level: pd.DataFrame,
                                eq_tbl: pd.DataFrame,
                                prov_col_panel="provcd",
                                prov_col_cpi="province",
                                base_cpi_col="cpi_level_2010eq100",
                                money_synonyms: dict = None,
                                out_suffix_real="_real2010",
                                out_suffix_eqpc="_eqpc",
                                out_suffix_real_eqpc="_real2010_eqpc"):

    df = panel_clean.copy()


    df[prov_col_panel] = pd.to_numeric(df[prov_col_panel], errors="coerce").astype("Int64")
    df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

    cpi_level = cpi_level.copy()
    cpi_level[prov_col_cpi] = pd.to_numeric(cpi_level[prov_col_cpi], errors="coerce").astype("Int64")

    df = df.merge(cpi_level[[prov_col_cpi, "year", base_cpi_col]],
                  left_on=[prov_col_panel, "year"],
                  right_on=[prov_col_cpi, "year"],
                  how="left").drop(columns=[prov_col_cpi])


    df = df.merge(eq_tbl, on=["year","fid"], how="left")


    if money_synonyms is None:
      money_synonyms = {
        "hh_inc_net": ["hh_inc_net","faminc_net","家庭纯收入"],
        "hh_wage": ["hh_wage","finc","家庭工资性收入"],
        "hh_property": ["hh_property","fproperty","财产性收入"],
        "hh_transfer": ["hh_transfer","welfare","转移性收入"],
        "hh_operate": ["hh_operate","foperate_net","调整后的经营性纯收入（包括农业生产和非农经营）"],
        "hh_cons": ["hh_cons","pce","居民消费性支出-加总"],
        "hh_asset": ["hh_asset","total_asset","家庭净资产（元）"],
        "edu_total": ["edu_total","wd5total","过去12个月教育总支出(元)","过去一年教育总支出(元)"],
        "edu_tutor": ["edu_tutor","wd503m","过去12个月课外辅导费(元)","课外辅导费(元)"],
        "edu_school":["edu_school","wd501b","过去12个月学校教育支出(元)","学校教育支出(元)"],
      }


    targets = []
    for std, cands in money_synonyms.items():
        if std in df.columns:
            targets.append(std)
        else:
            for c in cands:
                if c in df.columns:
                    targets.append(c)
                    break


    for col in targets:
        df[f"{col}{out_suffix_real}"] = df[col] * (100.0 / df[base_cpi_col])


    for col in targets:
        df[f"{col}{out_suffix_eqpc}"] = df[col] / df["eq_size"]


    for col in targets:
        df[f"{col}{out_suffix_real_eqpc}"] = df[f"{col}{out_suffix_real}"] / df["eq_size"]


    miss_cpi = df[df[base_cpi_col].isna()][["provcd","year"]].drop_duplicates()
    if not miss_cpi.empty:
        print("Province-year combinations missing CPI:\n", miss_cpi.head())
    miss_eq = df[df["eq_size"].isna()][["year","fid"]].drop_duplicates()
    if not miss_eq.empty:
        print("Household-year combinations missing equivalence scale:\n", miss_eq.head())

    return df


cpi_wide = pd.read_csv(DATA_ROOT / 'CPI by province.csv')


cpi_level = build_cpi_level_from_wide(
    cpi_wide,
    prov_col="province",
    base_year=2010
)


famconf_by_year = {
    2010: famconf_2010,
    2012: famconf_2012,
    2014: famconf_2014,
    2016: famconf_2016,
    2018: famconf_2018,
    2020: famconf_2020,
    2022: famconf_2022
}
eq_tbl = compute_eq_size_from_famconf(famconf_by_year, child_age_cut=16)


panel_clean = add_cpi_eq_and_make_amounts(
    panel_clean,
    cpi_level=cpi_level,
    eq_tbl=eq_tbl,
    prov_col_panel="provcd",
    prov_col_cpi="province",
    base_cpi_col="cpi_level_2010eq100"
)


cols_peek = ["year","fid","eq_size","cpi_level_2010eq100",
             "hh_cons","hh_cons_real2010","hh_cons_eqpc","hh_cons_real2010_eqpc",
             "edu_total","edu_total_real2010_eqpc"]
print(panel_clean[[c for c in cols_peek if c in panel_clean.columns]].head())


if "ind_income" in panel_clean.columns:
    panel_clean["ind_income_real2010"] = (
        panel_clean["ind_income"] * (100.0 / panel_clean["cpi_level_2010eq100"])
    )


def weighted_median(x, w):
    x, w = np.asarray(x, dtype=float), np.asarray(w, dtype=float)
    m = ~np.isnan(x) & ~np.isnan(w) & (w > 0)
    x, w = x[m], w[m]
    if x.size == 0:
        return np.nan
    order = np.argsort(x)
    x, w = x[order], w[order]
    cw = np.cumsum(w) / np.sum(w)
    return x[cw >= 0.5][0]


df10 = panel_clean[panel_clean["year"] == 2010].copy()


scale_main = weighted_median(df10["hh_wage_real2010_eqpc"], df10["w_hh_xs"])


adult_mask = (df10["age"] >= 18) & (df10["age"] <= 60)
employed = df10["employ"] == 1
scale_alt = weighted_median(
    df10.loc[adult_mask & employed, "ind_income_real2010"],
    df10.loc[adult_mask & employed, "w_ind_xs"]
)

print("Main normalization scale (weighted median equivalized household wage income) =", scale_main)
print("Alternative normalization scale (weighted median employed-adult income) =", scale_alt)


to_std = [c for c in panel_clean.columns if c.endswith("_real2010_eqpc")]
for col in to_std:
    panel_clean[f"{col}_std"] = panel_clean[col] / scale_main


if "ind_income_real2010" in panel_clean.columns:
    panel_clean["ind_income_real2010_std"] = panel_clean["ind_income_real2010"] / scale_main


YEARS = {2016, 2018, 2020, 2022}
val_col = "edu_school_real2010_eqpc_std"
pub_col = "edu_public"
w_col   = "w_hh_xs"


df = panel_clean.loc[
    panel_clean["year"].isin(YEARS) &
    panel_clean[val_col].notna() &
    panel_clean[pub_col].notna() &
    panel_clean[w_col].notna()
].copy()


hh = (df.groupby(["year","fid"], as_index=False)
        .agg(**{
            val_col: (val_col, "first"),
            pub_col+"_min": (pub_col, "min"),
            pub_col+"_max": (pub_col, "max"),
            w_col: (w_col, "first")
        }))


hh["is_public_hh"] = (hh[pub_col+"_min"]==1) & (hh[pub_col+"_max"]==1)
hh["is_public_hh"] = hh["is_public_hh"].astype(int)


hh_pub = hh.loc[(hh["is_public_hh"]==1) & (hh[val_col] > 0)].copy()


def weighted_median(x, w):
    x = np.asarray(x, dtype=float)
    w = np.asarray(w, dtype=float)
    m = ~np.isnan(x) & ~np.isnan(w) & (w>0)
    if not m.any():
        return np.nan
    x, w = x[m], w[m]
    order = np.argsort(x)
    x, w = x[order], w[order]
    cw = np.cumsum(w) / w.sum()
    return x[cw >= 0.5][0]

es_median = weighted_median(hh_pub[val_col], hh_pub[w_col])
print("e_s (public-school education expenditure), weighted median =", es_median)


outpath = OUTPUT_DIR / 'panel_clean_processed.csv'
panel_clean.to_csv(outpath, index=False)
