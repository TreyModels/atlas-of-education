suppressPackageStartupMessages({
  library(dplyr)
  library(readr)
})

project_root <- normalizePath(
  Sys.getenv("PRIVATE_TUTORING_PROJECT_ROOT", unset = getwd()),
  winslash = "/",
  mustWork = FALSE
)

data_path <- Sys.getenv(
  "CALIBRATION_DATA_PATH",
  unset = file.path(project_root, "data", "panel_clean_processed.csv")
)

output_dir <- Sys.getenv(
  "CALIBRATION_OUTPUT_DIR",
  unset = file.path(project_root, "output", "calibration")
)

dir.create(output_dir, recursive = TRUE, showWarnings = FALSE)

if (!file.exists(data_path)) {
  stop(
    paste0(
      "Calibration data file not found: ", data_path,
      "\nSet CALIBRATION_DATA_PATH or place panel_clean_processed.csv in the data directory."
    )
  )
}

required_columns <- c(
  "year", "age", "pid", "pid_f", "pid_m", "gender", "urban", "provcd",
  "edu_highest", "edu_years", "employ", "ind_income_real2010_std",
  "w_ind_xs", "w_hh_xs", "fid", "in_school", "math_score", "word_score",
  "digit_span_fw", "digit_span_bw", "mem_immed", "mem_delay",
  "edu_total_real2010_eqpc", "edu_school_real2010_eqpc",
  "edu_tutor_real2010_eqpc", "edu_total_real2010_eqpc_std",
  "edu_school_real2010_eqpc_std", "edu_tutor_real2010_eqpc_std",
  "tutor_class_part", "hh_inc_net_real2010_eqpc",
  "hh_cons_real2010_eqpc", "hh_inc_net_real2010_eqpc_std"
)

raw_data <- read_csv(data_path, show_col_types = FALSE)
missing_columns <- setdiff(required_columns, names(raw_data))
if (length(missing_columns) > 0) {
  stop(
    paste0(
      "The following required columns are missing: ",
      paste(missing_columns, collapse = ", ")
    )
  )
}

weighted_mean_safe <- function(x, w) {
  keep <- is.finite(x) & is.finite(w) & w > 0
  if (!any(keep)) return(NA_real_)
  stats::weighted.mean(x[keep], w[keep])
}

weighted_quantile <- function(x, w, probs) {
  keep <- is.finite(x) & is.finite(w) & w > 0
  x <- x[keep]
  w <- w[keep]
  if (length(x) == 0) return(rep(NA_real_, length(probs)))

  ord <- order(x)
  x <- x[ord]
  w <- w[ord]
  cumulative_weight <- cumsum(w) / sum(w)

  vapply(
    probs,
    function(prob) x[which(cumulative_weight >= prob)[1]],
    numeric(1)
  )
}

group_z_score <- function(x, year, age) {
  ave(
    as.numeric(x), year, age,
    FUN = function(values) {
      valid <- is.finite(values)
      output <- rep(NA_real_, length(values))
      if (sum(valid) < 2) return(output)
      scale_value <- sd(values[valid])
      if (!is.finite(scale_value) || scale_value == 0) {
        output[valid] <- 0
      } else {
        output[valid] <- (values[valid] - mean(values[valid])) / scale_value
      }
      output
    }
  )
}

positive_floor <- function(x, divisor = 10) {
  positive_values <- x[is.finite(x) & x > 0]
  if (length(positive_values) == 0) return(rep(NA_real_, length(x)))
  floor_value <- min(positive_values) / divisor
  ifelse(is.finite(x) & x > 0, x, floor_value)
}

trim_vector <- function(x, lower = 0.01, upper = 0.99) {
  x <- x[is.finite(x)]
  if (length(x) == 0) return(x)
  bounds <- quantile(x, probs = c(lower, upper), na.rm = TRUE, names = FALSE)
  x[x >= bounds[1] & x <= bounds[2]]
}

df <- raw_data %>%
  mutate(
    year = as.integer(year),
    age = as.numeric(age),
    pid = suppressWarnings(as.integer(pid)),
    pid_f = suppressWarnings(as.integer(pid_f)),
    pid_m = suppressWarnings(as.integer(pid_m)),
    gender = factor(gender),
    urban = factor(urban),
    provcd = factor(provcd),
    edu_highest = as.integer(edu_highest),
    edu_years = as.numeric(edu_years),
    w_ind_xs = as.numeric(w_ind_xs),
    w_hh_xs = as.numeric(w_hh_xs),
    educ_track = case_when(
      edu_highest <= 4 ~ 0L,
      edu_highest == 5 ~ 1L,
      edu_highest >= 6 ~ 2L,
      TRUE ~ NA_integer_
    ),
    d1 = as.integer(educ_track == 1L),
    d2 = as.integer(educ_track == 2L)
  )

df <- df %>%
  mutate(
    school_expenditure = case_when(
      is.na(edu_school_real2010_eqpc) &
        !is.na(edu_tutor_real2010_eqpc) &
        !is.na(edu_total_real2010_eqpc) ~
        pmax(edu_total_real2010_eqpc - edu_tutor_real2010_eqpc, 0),
      TRUE ~ edu_school_real2010_eqpc
    ),
    tutor_expenditure = case_when(
      is.na(edu_tutor_real2010_eqpc) &
        !is.na(school_expenditure) &
        !is.na(edu_total_real2010_eqpc) ~
        pmax(edu_total_real2010_eqpc - school_expenditure, 0),
      TRUE ~ edu_tutor_real2010_eqpc
    ),
    school_expenditure_std = case_when(
      is.na(edu_school_real2010_eqpc_std) &
        !is.na(edu_tutor_real2010_eqpc_std) &
        !is.na(edu_total_real2010_eqpc_std) ~
        pmax(edu_total_real2010_eqpc_std - edu_tutor_real2010_eqpc_std, 0),
      TRUE ~ edu_school_real2010_eqpc_std
    ),
    tutor_expenditure_std = case_when(
      is.na(edu_tutor_real2010_eqpc_std) &
        !is.na(school_expenditure_std) &
        !is.na(edu_total_real2010_eqpc_std) ~
        pmax(edu_total_real2010_eqpc_std - school_expenditure_std, 0),
      TRUE ~ edu_tutor_real2010_eqpc_std
    )
  )

estimate_college_wage_gains <- function(data) {
  sample <- data %>%
    filter(
      age >= 25, age <= 55,
      employ == 1,
      is.finite(ind_income_real2010_std),
      ind_income_real2010_std > 0,
      !is.na(educ_track),
      is.finite(w_ind_xs),
      w_ind_xs > 0
    ) %>%
    mutate(log_wage = log(ind_income_real2010_std))

  model <- lm(
    log_wage ~ d1 + d2 + gender + poly(age, 2, raw = TRUE) +
      urban + provcd + factor(year),
    data = sample
  )

  delta <- c(
    `0` = 0,
    `1` = exp(unname(coef(model)["d1"])) - 1,
    `2` = exp(unname(coef(model)["d2"])) - 1
  )

  sample$residual <- resid(model)

  residual_sd <- sample %>%
    group_by(educ_track) %>%
    summarise(
      sd_log_wage_residual = sqrt(
        weighted.mean(residual^2, w = w_ind_xs, na.rm = TRUE)
      ),
      n = n(),
      .groups = "drop"
    ) %>%
    mutate(
      delta = delta[as.character(educ_track)],
      sd_eta = (1 + delta) * sd_log_wage_residual
    )

  list(
    model = model,
    parameters = residual_sd
  )
}

estimate_inheritance <- function(data) {
  parents <- data %>%
    filter(!is.na(pid), is.finite(edu_years)) %>%
    group_by(pid) %>%
    summarise(h_parent = max(edu_years, na.rm = TRUE), .groups = "drop") %>%
    rename(pid_parent = pid)

  sample <- data %>%
    filter(age >= 25, age <= 35) %>%
    mutate(
      pid_parent = coalesce(pid_f, pid_m),
      cohort = factor(year - age)
    ) %>%
    left_join(parents, by = "pid_parent") %>%
    filter(
      is.finite(h_parent),
      is.finite(edu_years),
      is.finite(w_ind_xs),
      w_ind_xs > 0
    ) %>%
    mutate(
      edu_years_z = as.numeric(scale(edu_years)),
      h_parent_z = as.numeric(scale(h_parent))
    )

  model <- lm(
    edu_years_z ~ h_parent_z + gender + urban + provcd + cohort,
    data = sample,
    weights = w_ind_xs
  )

  residual <- resid(model)

  tibble(
    parameter = c("theta_inheritance", "sigma_inheritance"),
    value = c(
      unname(coef(model)["h_parent_z"]),
      sqrt(weighted.mean(residual^2, w = sample$w_ind_xs, na.rm = TRUE))
    ),
    sample_size = nrow(sample)
  )
}

estimate_education_aggregator <- function(data) {
  sample <- data %>%
    filter(
      is.finite(math_score),
      is.finite(school_expenditure),
      is.finite(tutor_expenditure),
      school_expenditure >= 0,
      tutor_expenditure >= 0,
      is.finite(age)
    ) %>%
    mutate(
      math_z = as.numeric(scale(math_score)),
      es_pos = positive_floor(school_expenditure),
      p_pos = positive_floor(tutor_expenditure),
      log_es = log(es_pos),
      log_p = log(p_pos)
    ) %>%
    filter(is.finite(math_z), is.finite(log_es), is.finite(log_p))

  elasticity_model <- lm(math_z ~ log_es + log_p + age, data = sample)
  beta_school <- unname(coef(elasticity_model)["log_es"])
  beta_tutor <- unname(coef(elasticity_model)["log_p"])
  lambda_hat <- beta_school / (beta_school + beta_tutor)

  ssr_for_mu <- function(mu) {
    if (abs(mu) < 1e-5) {
      aggregate_input <- with(
        sample,
        es_pos^lambda_hat * p_pos^(1 - lambda_hat)
      )
    } else {
      aggregate_input <- with(
        sample,
        (lambda_hat * es_pos^mu +
           (1 - lambda_hat) * p_pos^mu)^(1 / mu)
      )
    }

    fit <- lm(sample$math_z ~ aggregate_input + sample$age)
    sum(resid(fit)^2)
  }

  optimum <- optimize(ssr_for_mu, interval = c(-1, 1))

  tibble(
    parameter = c(
      "lambda_school_weight",
      "mu_substitution_parameter",
      "elasticity_of_substitution"
    ),
    value = c(
      lambda_hat,
      optimum$minimum,
      1 / (1 - optimum$minimum)
    ),
    sample_size = nrow(sample)
  )
}

estimate_tutoring_productivity <- function(data) {
  indexed_data <- data %>%
    mutate(
      math_z_group = group_z_score(math_score, year, age),
      word_z_group = group_z_score(word_score, year, age),
      forward_z_group = group_z_score(digit_span_fw, year, age),
      backward_z_group = group_z_score(digit_span_bw, year, age),
      immediate_z_group = group_z_score(mem_immed, year, age),
      delayed_z_group = group_z_score(mem_delay, year, age),
      exam_index = rowMeans(
        cbind(math_z_group, word_z_group),
        na.rm = TRUE
      ),
      skill_index = rowMeans(
        cbind(
          forward_z_group,
          backward_z_group,
          immediate_z_group,
          delayed_z_group
        ),
        na.rm = TRUE
      ),
      exam_index = ifelse(is.nan(exam_index), NA_real_, exam_index),
      skill_index = ifelse(is.nan(skill_index), NA_real_, skill_index)
    )

  prepare_sample <- function(data, outcome) {
    data %>%
      filter(
        age >= 6, age <= 15,
        is.finite(.data[[outcome]]),
        is.finite(school_expenditure),
        is.finite(tutor_expenditure)
      ) %>%
      mutate(
        es_pos = positive_floor(school_expenditure),
        p_pos = positive_floor(tutor_expenditure),
        log_es = log(es_pos),
        log_p = log(p_pos)
      ) %>%
      filter(is.finite(log_es), is.finite(log_p))
  }

  exam_sample <- prepare_sample(indexed_data, "exam_index")
  skill_sample <- prepare_sample(indexed_data, "skill_index")

  exam_model <- lm(
    exam_index ~ log_es + log_p + age + gender + urban + provcd,
    data = exam_sample
  )
  skill_model <- lm(
    skill_index ~ log_es + log_p + age + gender + urban + provcd,
    data = skill_sample
  )

  beta_exam <- unname(coef(exam_model)["log_p"])
  beta_skill <- unname(coef(skill_model)["log_p"])

  tibble(
    parameter = "omega_tutoring_productivity",
    value = beta_skill / beta_exam,
    exam_sample_size = nrow(exam_sample),
    skill_sample_size = nrow(skill_sample)
  )
}

estimate_saving_rate <- function(data) {
  household_year <- data %>%
    filter(
      !is.na(fid), !is.na(year),
      is.finite(hh_inc_net_real2010_eqpc),
      is.finite(hh_cons_real2010_eqpc),
      hh_inc_net_real2010_eqpc > 0,
      hh_cons_real2010_eqpc > 0,
      hh_cons_real2010_eqpc <= hh_inc_net_real2010_eqpc
    ) %>%
    group_by(fid, year) %>%
    summarise(
      household_income = first(hh_inc_net_real2010_eqpc),
      household_consumption = first(hh_cons_real2010_eqpc),
      weight = first(w_hh_xs),
      .groups = "drop"
    ) %>%
    mutate(saving_rate = 1 - household_consumption / household_income)

  bounds <- quantile(
    household_year$saving_rate,
    probs = c(0.01, 0.99),
    na.rm = TRUE,
    names = FALSE
  )

  trimmed <- household_year %>%
    filter(saving_rate >= bounds[1], saving_rate <= bounds[2])

  tibble(
    target = c("saving_rate_mean", "saving_rate_weighted_mean"),
    value = c(
      mean(trimmed$saving_rate, na.rm = TRUE),
      weighted_mean_safe(trimmed$saving_rate, trimmed$weight)
    ),
    sample_size = nrow(trimmed)
  )
}

estimate_tutoring_targets <- function(data) {
  sample <- data %>%
    filter(
      year >= 2018, year <= 2020,
      age >= 12, age <= 18,
      is.finite(hh_inc_net_real2010_eqpc_std),
      hh_inc_net_real2010_eqpc_std > 0
    ) %>%
    mutate(
      tutor_any = as.integer(
        (!is.na(tutor_expenditure_std) & tutor_expenditure_std > 0) |
          tutor_class_part == 1
      ),
      tutor_share = tutor_expenditure_std / hh_inc_net_real2010_eqpc_std
    )

  participant_shares <- sample$tutor_share[
    sample$tutor_any == 1 & is.finite(sample$tutor_share)
  ]
  participant_shares <- trim_vector(participant_shares, 0.01, 0.99)

  tibble(
    target = c(
      "tutoring_participation_rate",
      "tutoring_intensity_conditional"
    ),
    value = c(
      mean(sample$tutor_any, na.rm = TRUE),
      mean(participant_shares, na.rm = TRUE)
    ),
    sample_size = nrow(sample)
  )
}

estimate_admission_gradient <- function(data) {
  indexed_data <- data %>%
    mutate(
      math_z_group = group_z_score(math_score, year, age),
      word_z_group = group_z_score(word_score, year, age),
      exam_index = rowMeans(
        cbind(math_z_group, word_z_group),
        na.rm = TRUE
      ),
      exam_index = ifelse(is.nan(exam_index), NA_real_, exam_index)
    )

  child_exam <- indexed_data %>%
    filter(
      age >= 6, age <= 18,
      in_school == 1,
      is.finite(exam_index),
      !is.na(pid)
    ) %>%
    group_by(pid) %>%
    summarise(
      exam = mean(exam_index, na.rm = TRUE),
      weight = max(w_ind_xs, na.rm = TRUE),
      .groups = "drop"
    )

  adult_college <- indexed_data %>%
    filter(age >= 22, !is.na(edu_highest), !is.na(pid)) %>%
    group_by(pid) %>%
    summarise(
      final_education = max(edu_highest, na.rm = TRUE),
      college = as.integer(final_education >= 5),
      .groups = "drop"
    )

  linked_sample <- child_exam %>%
    inner_join(adult_college, by = "pid") %>%
    filter(is.finite(exam), is.finite(weight), weight > 0)

  thresholds <- weighted_quantile(
    linked_sample$exam,
    linked_sample$weight,
    c(0.20, 0.80)
  )

  low_group <- linked_sample %>% filter(exam <= thresholds[1])
  high_group <- linked_sample %>% filter(exam >= thresholds[2])

  low_rate <- weighted_mean_safe(low_group$college, low_group$weight)
  high_rate <- weighted_mean_safe(high_group$college, high_group$weight)

  tibble(
    target = c(
      "college_rate_bottom_exam_quintile",
      "college_rate_top_exam_quintile",
      "college_admission_gradient"
    ),
    value = c(low_rate, high_rate, high_rate - low_rate),
    sample_size = nrow(linked_sample)
  )
}

estimate_income_targets <- function(data) {
  wage_sample <- data %>%
    filter(
      age >= 22, age <= 60,
      employ == 1,
      is.finite(ind_income_real2010_std),
      ind_income_real2010_std > 0
    ) %>%
    mutate(log_wage = log(ind_income_real2010_std))

  trimmed_log_wage <- trim_vector(wage_sample$log_wage, 0.01, 0.99)

  tibble(
    target = c(
      "mean_log_individual_income",
      "sd_log_individual_income",
      "geometric_mean_individual_income"
    ),
    value = c(
      mean(trimmed_log_wage),
      sd(trimmed_log_wage),
      exp(mean(trimmed_log_wage))
    ),
    sample_size = length(trimmed_log_wage)
  )
}

estimate_education_share <- function(data) {
  household_year <- data %>%
    filter(
      age >= 12, age <= 18,
      in_school == 1,
      is.finite(edu_total_real2010_eqpc),
      is.finite(hh_inc_net_real2010_eqpc),
      hh_inc_net_real2010_eqpc > 0
    ) %>%
    group_by(fid, year) %>%
    summarise(
      education_expenditure = first(edu_total_real2010_eqpc),
      household_income = first(hh_inc_net_real2010_eqpc),
      weight = first(w_hh_xs),
      .groups = "drop"
    ) %>%
    mutate(education_share = education_expenditure / household_income)

  income_bounds <- quantile(
    household_year$household_income,
    probs = c(0.05, 0.95),
    na.rm = TRUE,
    names = FALSE
  )

  trimmed_income <- household_year %>%
    filter(
      household_income >= income_bounds[1],
      household_income <= income_bounds[2]
    )

  share_bounds <- quantile(
    trimmed_income$education_share,
    probs = c(0.01, 0.99),
    na.rm = TRUE,
    names = FALSE
  )

  final_sample <- trimmed_income %>%
    filter(
      education_share >= share_bounds[1],
      education_share <= share_bounds[2]
    )

  tibble(
    target = c(
      "education_expenditure_share_median",
      "education_expenditure_share_weighted_median"
    ),
    value = c(
      median(final_sample$education_share, na.rm = TRUE),
      weighted_quantile(
        final_sample$education_share,
        final_sample$weight,
        0.5
      )
    ),
    sample_size = nrow(final_sample)
  )
}

estimate_consumption_growth <- function(data) {
  sample <- data %>%
    filter(
      is.finite(hh_cons_real2010_eqpc),
      is.finite(hh_inc_net_real2010_eqpc),
      hh_inc_net_real2010_eqpc > 0,
      hh_cons_real2010_eqpc > 0,
      age >= 35, age <= 45
    ) %>%
    mutate(log_consumption = log(hh_cons_real2010_eqpc))

  bounds <- quantile(
    sample$log_consumption,
    probs = c(0.01, 0.99),
    na.rm = TRUE,
    names = FALSE
  )

  sample <- sample %>%
    filter(
      log_consumption >= bounds[1],
      log_consumption <= bounds[2]
    )

  young_mean <- sample %>%
    filter(age >= 35, age <= 39) %>%
    summarise(value = mean(log_consumption, na.rm = TRUE)) %>%
    pull(value)

  older_mean <- sample %>%
    filter(age >= 40, age <= 45) %>%
    summarise(value = mean(log_consumption, na.rm = TRUE)) %>%
    pull(value)

  log_difference <- older_mean - young_mean

  tibble(
    target = c(
      "log_consumption_difference_40_45_vs_35_39",
      "consumption_ratio_40_45_vs_35_39"
    ),
    value = c(log_difference, exp(log_difference)),
    sample_size = nrow(sample)
  )
}

estimate_tutoring_income_gradient <- function(data) {
  sample <- data %>%
    filter(
      year >= 2018, year <= 2020,
      age >= 12, age <= 18,
      is.finite(hh_inc_net_real2010_eqpc_std),
      hh_inc_net_real2010_eqpc_std > 0
    ) %>%
    mutate(
      tutor_any = as.integer(
        (!is.na(tutor_expenditure_std) & tutor_expenditure_std > 0) |
          tutor_class_part == 1
      ),
      income = hh_inc_net_real2010_eqpc_std,
      weight = ifelse(
        is.finite(w_ind_xs) & w_ind_xs > 0,
        w_ind_xs,
        1
      )
    )

  income_bounds <- quantile(
    sample$income,
    probs = c(0.01, 0.99),
    na.rm = TRUE,
    names = FALSE
  )

  sample <- sample %>%
    filter(income >= income_bounds[1], income <= income_bounds[2])

  income_breaks <- seq(
    from = income_bounds[1],
    to = income_bounds[2],
    length.out = 6
  )

  sample <- sample %>%
    mutate(
      income_group = cut(
        income,
        breaks = income_breaks,
        include.lowest = TRUE,
        right = TRUE,
        labels = paste0("G", 1:5)
      )
    )

  group_rates <- sample %>%
    group_by(income_group) %>%
    summarise(
      participation_rate = weighted_mean_safe(tutor_any, weight),
      n = n(),
      .groups = "drop"
    )

  bottom_rate <- group_rates %>%
    filter(income_group %in% c("G1", "G2")) %>%
    summarise(value = mean(participation_rate, na.rm = TRUE)) %>%
    pull(value)

  top_rate <- group_rates %>%
    filter(income_group %in% c("G4", "G5")) %>%
    summarise(value = mean(participation_rate, na.rm = TRUE)) %>%
    pull(value)

  write_csv(
    group_rates,
    file.path(output_dir, "tutoring_participation_by_income_group.csv")
  )

  tibble(
    target = c(
      "tutoring_participation_bottom_two_income_groups",
      "tutoring_participation_top_two_income_groups",
      "tutoring_participation_income_gradient"
    ),
    value = c(bottom_rate, top_rate, top_rate - bottom_rate),
    sample_size = nrow(sample)
  )
}

college_wage_results <- estimate_college_wage_gains(df)
inheritance_results <- estimate_inheritance(df)
education_aggregator_results <- estimate_education_aggregator(df)
tutoring_productivity_results <- estimate_tutoring_productivity(df)

parameter_table <- bind_rows(
  college_wage_results$parameters %>%
    transmute(
      parameter = paste0("delta_college_track_", educ_track),
      value = delta,
      sample_size = n
    ),
  college_wage_results$parameters %>%
    transmute(
      parameter = paste0("sd_eta_college_track_", educ_track),
      value = sd_eta,
      sample_size = n
    ),
  inheritance_results,
  education_aggregator_results,
  tutoring_productivity_results %>%
    transmute(
      parameter,
      value,
      sample_size = pmin(exam_sample_size, skill_sample_size)
    )
)

target_table <- bind_rows(
  estimate_saving_rate(df),
  estimate_tutoring_targets(df),
  estimate_admission_gradient(df),
  estimate_income_targets(df),
  estimate_education_share(df),
  estimate_consumption_growth(df),
  estimate_tutoring_income_gradient(df)
)

write_csv(
  parameter_table,
  file.path(output_dir, "calibrated_parameters.csv")
)
write_csv(
  target_table,
  file.path(output_dir, "calibration_targets.csv")
)
write_csv(
  college_wage_results$parameters,
  file.path(output_dir, "college_track_wage_parameters.csv")
)

capture.output(
  summary(college_wage_results$model),
  file = file.path(output_dir, "college_wage_regression.txt")
)

print(parameter_table)
print(target_table)
cat("\nCalibration outputs saved to:", output_dir, "\n")
